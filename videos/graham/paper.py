"""Cut-paper scenes, drawn by us and moved like stop-motion (12.5 pictures a second). Where no photograph exists, these stand in; nobody's face is drawn."""
import os,sys,math,subprocess,random,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/'; O=D+'/assets/cards/'; W,H=1920,1080; S=2
AN=D+'/../../tools/fonts/Anton-Regular.ttf'; BE=D+'/../../tools/fonts/BebasNeue-Regular.ttf'; MO='/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'; SI='/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
CREAM,NAVY,SKY,YEL,RED,INK,WHITE,BROWN,GREEN,GREY=(243,235,216),(27,42,68),(160,194,214),(255,212,44),(200,52,42),(20,20,26),(252,250,244),(150,92,48),(74,112,78),(120,126,132)
@lru_cache(None)
def F(p,s): return ImageFont.truetype(p,s)
@lru_cache(None)
def noise(seed=1):
    r=np.random.default_rng(seed); a=cv2.resize(r.standard_normal((H//3,W//3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*4+cv2.resize(r.standard_normal((34,60)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*5
    return a[...,None]
def sheet(c,seed=1,vig=.35):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-vig*np.clip(((xx/W-.5)/.55)**2+((yy/H-.48)/.55)**2-.2,0,1.3)[...,None]
    return Image.fromarray(((np.ones((H,W,3),np.float32)*c+noise(seed))*v).clip(0,255).astype(np.uint8)).convert('RGBA')
def plate(n,dark=1.0,blur=0):
    im=cv2.resize(cv2.imread(I+'c_'+n+'.jpg'),(W,H),interpolation=cv2.INTER_AREA); im=cv2.GaussianBlur(im,(0,0),blur) if blur else im
    return Image.fromarray((im[...,::-1]*dark).clip(0,255).astype(np.uint8)).convert('RGBA')
class Cut:
    """A piece of paper: draw on .d in its own pixels; done() gives it a white edge and a shadow."""
    def __init__(s,w,h): s.w,s.h=w,h; s.im=Image.new('RGBA',((w+80)*S,(h+80)*S),(0,0,0,0)); s.dr=ImageDraw.Draw(s.im)
    def P(s,p): return [((x+40)*S,(y+40)*S) for x,y in p]
    def poly(s,p,c): s.dr.polygon(s.P(p),fill=c); return s
    def rect(s,x0,y0,x1,y1,c,r=0): s.dr.rounded_rectangle([*s.P([(x0,y0)])[0],*s.P([(x1,y1)])[0]],r*S,fill=c); return s
    def ell(s,x,y,rx,ry,c): s.dr.ellipse([*s.P([(x-rx,y-ry)])[0],*s.P([(x+rx,y+ry)])[0]],fill=c); return s
    def line(s,p,c,w): s.dr.line(s.P(p),fill=c,width=int(w*S),joint='curve'); return s
    def text(s,x,y,t,f,z,c=INK,a='mm'): s.dr.text(s.P([(x,y)])[0],t,font=F(f,int(z*S)),fill=c,anchor=a); return s
    def paste(s,im,x,y): s.im.alpha_composite(im.resize((im.width*S,im.height*S)),(int((x+40)*S),int((y+40)*S))); return s
    def done(s,edge=5,shadow=.5):
        im=s.im.resize((s.im.width//S,s.im.height//S),Image.LANCZOS); a=im.getchannel('A'); n=np.asarray(im).astype(np.float32); k=noise(7)[:im.height,:im.width] if im.height<=H and im.width<=W else 0; n[...,:3]=(n[...,:3]+k*1.3).clip(0,255); im=Image.fromarray(n.astype(np.uint8))
        o=Image.new('RGBA',im.size,(0,0,0,0)); e=a.filter(ImageFilter.MaxFilter(edge*2+1)) if edge else a
        sh=Image.new('RGBA',im.size,(8,10,20,255)); m=Image.new('L',im.size,0); m.paste(e.point(lambda v:int(v*shadow)),(7,11)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(7))); o.alpha_composite(sh)
        if edge: w=Image.new('RGBA',im.size,WHITE+(255,)); w.putalpha(e); o.alpha_composite(w)
        o.alpha_composite(im); return o
def ease(t,a,b): q=min(1,max(0,(t-a)/(b-a))) if b>a else float(t>=a); return q*q*(3-2*q)
def drop(t,a,d=.45): q=min(1,max(0,(t-a)/d)); return 1-(1-q)**3
class Show:
    def __init__(s,bg,dur=12,jit=1.0): s.bg=bg.convert('RGBA'); s.n=int(dur*12.5); s.jit=jit
    def put(s,fr,im,x,y,rot=0,sc=1,al=1,seed=0):
        if al<=0 or sc<=.01: return
        r=random.Random(seed*7919+s.k//3); x+=r.uniform(-1,1)*s.jit; y+=r.uniform(-1,1)*s.jit; rot+=r.uniform(-.18,.18)*s.jit
        if sc!=1: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
        if abs(rot)>.02: im=im.rotate(rot,Image.BILINEAR,expand=True)
        if al<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*al)))
        fr.alpha_composite(im,(0,0),(0,0)) if 0 else s._p(fr,im,int(x-im.width/2),int(y-im.height/2))
    def _p(s,fr,im,x,y):
        sx,sy=max(0,-x),max(0,-y); w,h=min(im.width-sx,W-max(0,x)),min(im.height-sy,H-max(0,y))
        if w>0 and h>0: fr.alpha_composite(im.crop((sx,sy,sx+w,sy+h)),(max(0,x),max(0,y)))
    def run(s,name,f,clicks=None):
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','12.5','-i','-','-r','25','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',O+name+'.mp4'],stdin=subprocess.PIPE)
        for s.k in range(s.n):
            fr=s.bg.copy(); t=s.k/12.5; r=f(fr,t); fr=r if r is not None else fr; p.stdin.write(fr.convert('RGB').tobytes())
        p.stdin.close(); p.wait()
def glow(fr,x,y,r,c,a):
    """light, added on top"""
    if a<=0: return fr
    n=np.asarray(fr.convert('RGB')).astype(np.float32); x0,x1=int(max(0,x-3*r)),int(min(W,x+3*r)); y0,y1=int(max(0,y-3*r)),int(min(H,y+3*r))
    if x1<=x0 or y1<=y0: return fr
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); g=np.exp(-(((xx-x)**2+(yy-y)**2)/(r*r)))[...,None]*a; n=n.copy(); n[y0:y1,x0:x1]+=g*np.array(c,np.float32); return Image.fromarray(n.clip(0,255).astype(np.uint8)).convert('RGBA')
def label(t,z=40,bg=INK,fg=WHITE,f=BE): w=int(F(f,z).getlength(t))+44; return Cut(w,int(z*1.4)).rect(0,0,w,int(z*1.4),bg).text(w/2,z*.74,t,f,z,fg).done(0,.5)
def clock(r,h,m,face=CREAM,nums=True):
    c=Cut(2*r,2*r).ell(r,r,r,r,INK).ell(r,r,r*.93,r*.93,face)
    for i in range(60):
        a=i*math.pi/30; L=.13 if i%5==0 else .05; c.line([(r+math.sin(a)*r*.88,r-math.cos(a)*r*.88),(r+math.sin(a)*r*(.88-L),r-math.cos(a)*r*(.88-L))],INK,r*(.03 if i%5==0 else .012))
    for L,w,a,col in ((.5,.06,(h%12+m/60)*math.pi/6,INK),(.76,.04,m*math.pi/30,INK)): c.line([(r-math.sin(a)*r*.1,r+math.cos(a)*r*.1),(r+math.sin(a)*r*L,r-math.cos(a)*r*L)],col,r*w)
    c.ell(r,r,r*.06,r*.06,RED); return c.done(0,.6)
def bag(h=430):
    sys.path.insert(0,D); import make_thumbnail as mt; b,m=mt.bag(); b=b.resize((int(b.width*h/b.height),h),Image.LANCZOS); m=m.resize(b.size,Image.LANCZOS); b,m=mt.pad(b,m,30); e=m.filter(ImageFilter.MaxFilter(9)); o=Image.new('RGBA',b.size,(0,0,0,0)); sh=Image.new('RGBA',b.size,(8,10,20,255)); k=Image.new('L',b.size,0); k.paste(e.point(lambda v:v//2),(7,11)); sh.putalpha(k.filter(ImageFilter.GaussianBlur(7))); o.alpha_composite(sh); w=Image.new('RGBA',b.size,WHITE+(255,)); w.putalpha(e); o.alpha_composite(w); b=b.convert('RGBA'); b.putalpha(m); o.alpha_composite(b); return o
def parcel(w=560,h=430,tag=True):
    c=Cut(w,h).rect(0,0,w,h,WHITE)
    for i in range(-h,w,66):                                                             # striped paper: green, red and white, as he described it
        for k,col in ((0,GREEN),(33,RED)): x=i+k; q=[(x,0),(x+17,0),(x+17+h*.4,h),(x+h*.4,h)]; q=[(min(w,max(0,a)),b) for a,b in q]; c.poly(q,col)
    if tag: c.rect(w*.62,h*.10,w*.95,h*.32,CREAM,6).text(w*.785,h*.21,'From us',SI,46,INK)
    return c.done(6)
def man(h,c=INK):
    w=h*.42; return Cut(int(w),int(h)).ell(w/2,h*.11,h*.085,h*.105,c).rect(w*.14,h*.235,w*.86,h*.62,c,h*.07).rect(w*.24,h*.55,w*.47,h,c,h*.03).rect(w*.53,h*.55,w*.76,h,c,h*.03).done(3,.4)
def truck(c=RED): return Cut(520,220).rect(0,90,300,170,c,8).rect(290,40,420,170,c,14).rect(400,90,520,170,c,12).rect(318,56,400,100,SKY,6).ell(95,176,42,42,INK).ell(95,176,17,17,GREY).ell(425,176,42,42,INK).ell(425,176,17,17,GREY).done(5)
def car(c=NAVY): return Cut(560,210).rect(0,90,560,165,c,26).poly([(110,95),(175,20),(380,20),(450,95)],c).poly([(140,90),(188,36),(270,36),(270,90)],SKY).poly([(284,90),(284,36),(372,36),(424,90)],SKY).ell(115,166,40,40,INK).ell(115,166,16,16,GREY).ell(440,166,40,40,INK).ell(440,166,16,16,GREY)
def airliner(w=1300,c=WHITE):
    k=w/1300; q=lambda P:[(x*k,y*k) for x,y in P]
    a=Cut(w,int(430*k)).poly(q([(20,232),(70,190),(150,172),(1010,172),(1180,205),(1290,205),(1290,216),(1100,262),(940,286),(150,286),(60,266)]),c).poly(q([(1010,176),(1150,20),(1235,20),(1222,210)]),c).poly(q([(1120,214),(1270,190),(1296,202),(1160,232)]),SKY).poly(q([(430,262),(640,262),(560,360),(380,372)]),SKY).poly(q([(1118,56),(1230,56),(1229,72),(1104,72)]),NAVY)
    for i in range(18): a.rect((210+i*42)*k,200*k,(228+i*42)*k,222*k,NAVY,3)
    a.rect(150*k,240*k,1020*k,250*k,NAVY)
    for x,y in ((452,280),(412,332)): a.rect((x-20)*k,(y-15)*k,(x+104)*k,(y+15)*k,GREY,13*k).poly(q([(x-28,y-60),(x-20,y-60),(x-17,y),(x-20,y+60),(x-28,y+60),(x-31,y)]),INK).ell((x-24)*k,y*k,9*k,9*k,RED)      # DC-6B: propellers
    return a
C={}
def card(f): C[f.__name__]=f; return f
@card
def title():
    bg=plate('hall2',.55); tg=Cut(1240,420).rect(0,0,1240,420,YEL,36).ell(80,210,34,34,NAVY).text(660,175,'PRECINCT ARCHIVE',AN,142,INK).text(660,325,'UNITED FLIGHT 629  ·  DENVER, 1955',BE,62,INK).done(8); st=Show(bg,12)
    def f(fr,t):
        e=drop(t,0,.35); st.put(fr,tg,960,540-(1-e)*700,-2.5+(1-e)*10+math.sin(t*2.2)*.35,1+.012*t,1,1)
    st.run('title',f)
@card
def scale():
    st=Show(sheet(SKY,2)); b=bag(880); base=Cut(1060,300).rect(0,0,1060,70,GREY,12).rect(120,70,940,300,INK,8).done(5); R=190; face=Cut(2*R,2*R).ell(R,R,R,R,INK).ell(R,R,R*.92,R*.92,WHITE)
    for i in range(21): a=math.radians(-130+13*i); face.line([(R+math.sin(a)*R*.85,R-math.cos(a)*R*.85),(R+math.sin(a)*R*(.7 if i%5==0 else .77),R-math.cos(a)*R*(.7 if i%5==0 else .77))],RED if i>9 else INK,7 if i%5==0 else 3)
    face=face.text(R,R*1.5,'POUNDS',BE,44).done(6); sm=Cut(330,260).line([(120,40),(120,8),(210,8),(210,40)],(70,44,30),12).rect(0,36,330,260,(112,66,40),18).rect(0,60,330,70,(70,44,30)).rect(150,120,180,150,YEL,4).done(5); nd=Cut(20,2*R).poly([(4,R+30),(16,R+30),(12,30),(8,30)],RED).ell(10,R,14,14,INK).done(0,.4); over=label('37 LB OVER',104,YEL,INK,AN)
    def f(fr,t):
        st.put(fr,b,760,430+min(0,-400+900*t) if t<.45 else 430+abs(math.sin(t*9))*6*max(0,1.3-t),0,1,1,1); st.put(fr,sm,335,735+min(0,-700+1500*max(0,t-.1)),0,1,1,8); st.put(fr,base,680,930); st.put(fr,face,1540,420,0,1,1,2); q=1-math.exp(-2.6*max(0,t-.4))*math.cos(7*max(0,t-.4)); st.put(fr,nd,1540,420,-(-130+205*q) if t>.4 else 130,1,1,3)
        if t>1.5: st.put(fr,over,1540,770,3,1+.25*(1-drop(t,1.5,.25)),1,4)
    st.run('scale',f)
@card
def straps():
    st=Show(sheet(CREAM,3)); b=bag(900); s1=Cut(70,520).rect(0,0,70,520,GREEN,6).rect(8,250,62,330,GREY,6).rect(20,266,50,314,GREEN,3).done(4)
    def f(fr,t): st.put(fr,b,980,455,0,1,1,1); st.put(fr,s1,860,655+(1-drop(t,.5))*700,6,1,1,2); st.put(fr,s1,1120,690+(1-drop(t,1.1))*700,5,1,1,3)
    st.run('straps',f)
@card
def machine():
    st=Show(sheet(NAVY,4)); m=Cut(720,860).rect(0,0,720,860,RED,40).rect(50,50,670,210,CREAM,16).text(360,100,'TRIP INSURANCE',AN,74).text(360,172,'25 CENTS EACH',BE,48).rect(90,270,630,460,INK,16).rect(300,520,420,548,INK,8).rect(90,620,630,790,GREY,12).rect(120,650,600,668,INK,6).done(8); q=Cut(120,120).ell(60,60,60,60,GREY).ell(60,60,50,50,(190,194,198)).text(60,62,'25¢',AN,42).done(3); T=[.5+.42*i for i in range(6)]; am=[6250*i for i in range(7)]
    L=[label(f'${a:,}',110,INK,YEL,AN) for a in am]; cap=label('OUR DRAWING',30)
    def f(fr,t):
        st.put(fr,m,620,560,0,1,1,1); k=sum(t>=a+.3 for a in T); st.put(fr,L[k],620,485,0,1+.14*max(0,1-(t-(T[k-1]+.3))/.2) if k else 1,1,2)
        for i,a in enumerate(T):
            if t>=a: e=min(1,(t-a)/.3); st.put(fr,q,1250-630*e if e<1 else 1290+(i%3)*190,300+365*e-260*e*(1-e)*2 if e<1 else 470+(i//3)*190,i*40+t*300*(e<1),1,1 if e<1 else .28,10+i)
        st.put(fr,cap,1770,1020,0,1,.8)
    st.run('machine',f)
@card
def coins():
    st=Show(sheet(CREAM,3)); q=Cut(230,230).ell(115,115,115,115,GREY).ell(115,115,98,98,(198,202,206)).text(115,118,'25¢',AN,84).done(6); a=label('$37,500',250,RED,WHITE,AN); b=label('PAYABLE TO HIM',104,INK,YEL,AN)
    def f(fr,t):
        for i in range(6):
            e=drop(t,.05+.16*i,.22); st.put(fr,q,345+i*246,300-(1-e)*420,(1-e)*90+i*13,1,1,i+1)
        if t>1.15: st.put(fr,a,960,610,-2,1+.3*(1-drop(t,1.15,.22)),1,9)
        if t>2.1: st.put(fr,b,960,860,1.5,1+.2*(1-drop(t,2.1,.22)),1,10)
    st.run('coins',f)
@card
def gauge():
    R=400; face=Cut(2*R,2*R).ell(R,R,R,R,INK).ell(R,R,R*.93,R*.93,WHITE)
    for i in range(41): a=math.radians(-130+6.5*i); m=i%5==0; face.line([(R+math.sin(a)*R*.87,R-math.cos(a)*R*.87),(R+math.sin(a)*R*(.72 if m else .8),R-math.cos(a)*R*(.72 if m else .8))],RED if i>19 else INK,10 if m else 4)
    face=face.text(R,R*1.5,'POUNDS',BE,80).done(8); nd=Cut(36,2*R).poly([(8,R+60),(28,R+60),(21,70),(15,70)],RED).ell(18,R,28,28,INK).done(0,.4); st=Show(sheet(SKY,2)); o=label('+37 LB',230,YEL,INK,AN)
    def f(fr,t):
        st.put(fr,face,700,560,0,1,1,1); q=1-math.exp(-3*t)*math.cos(8*t); st.put(fr,nd,700,560,-(-20+95*q),1,1,2)
        if t>.35: st.put(fr,o,1480,560,-4,1+.3*(1-drop(t,.35,.22)),1,3)
    st.run('gauge',f)
@card
def stamp():
    st=Show(plate('stand',.42,6)); p=Cut(980,600).rect(0,0,980,600,CREAM,8).rect(0,0,980,96,NAVY,8).text(490,50,'AIR TRIP POLICY  No. 3171',AN,58,WHITE).text(70,180,'LIFE OF      DAISIE E. KING',MO,38,INK,'lm').text(70,260,'PAYABLE TO   JACK G. GRAHAM',MO,38,INK,'lm').text(70,340,'AMOUNT       $37,500',MO,38,INK,'lm').text(70,420,'PREMIUM      $1.50',MO,38,INK,'lm').done(8); s=Cut(560,190).rect(0,0,560,190,RED+(0,)).line([(6,6),(554,6),(554,184),(6,184),(6,6)],RED,9).text(280,70,'NOV 1 1955',AN,62,RED).text(280,142,'6:16 PM',AN,62,RED).done(0,0); cap=label('REDRAWN FROM THE FBI REPORT',30)
    def f(fr,t): st.put(fr,p,960,540,-1.5,1+.012*t,1,1); (st.put(fr,s,1180,720,-9,1+.9*(1-drop(t,.8,.16)),1,2) if t>.8 else None); st.put(fr,cap,1690,1020,0,1,.85)
    st.run('stamp',f)
@card
def board():
    st=Show(plate('hall2',.5,4)); fr_=Cut(1500,420).rect(0,0,1500,420,INK,16).done(6); hd=label('DEPARTURES',56,INK,YEL,AN); K={}
    def cell(ch,c=YEL): 
        if (ch,c) not in K: K[ch,c]=Cut(84,120).rect(0,0,84,120,(44,46,54),8).text(42,60,ch,AN,82,c).rect(0,58,84,62,INK).done(0,.3)
        return K[ch,c]
    A="629 PORTLAND 6:30"; B="629 PORTLAND LATE"
    def f(fr,t):
        st.put(fr,fr_,960,560,0,1,1,1); st.put(fr,hd,460,285)
        for i in range(len(A)):
            a,b=A[i],B[i]; q=t-1.2-i*.05; ch=a if q<0 or a==b else (random.choice('ABCDEFGHKLMNPRSTU0123456789') if q<.55 else b)
            if ch!=' ': st.put(fr,cell(ch,RED if q>=.55 and i>12 else YEL),960+(i-8)*86,560,0,1,1,20+i)
    st.run('board',f)
def clk(name,h0,m0,h1,m1,t0,t1,bgc=None,pl=None,note=None,r=330):
    st=Show(sheet(bgc,5) if bgc else plate(pl,.5,5)); n=label(note,64,YEL,INK,AN) if note else None
    def f(fr,t): q=ease(t,t0,t1); m=h0*60+m0+(h1*60+m1-h0*60-m0)*q; st.put(fr,clock(r,int(m//60),m%60),960,500,0,1,1,1); (st.put(fr,n,960,945,-1.5,1,1,2) if n else None)
    st.run(name,f)
@card
def clock_gate(): clk('clock_gate',6,30,6,52,.4,5.2,pl='hall2',note='22 MINUTES LATE')
@card
def clock_gate2(): clk('clock_gate2',6,30,6,52,.0,.95,pl='field')
@card
def clock_seven(): clk('clock_seven',7,0,7,3,.5,6,pl='beetnight',note='7:00 PM')
@card
def clock_night(): clk('clock_night',11,36,12,1,.2,8,pl='corridor')
@card
def clock_1207(): clk('clock_1207',12,3,12,7,.0,1.6,pl='corridor')
def mapbase():
    m=Cut(1700,900).rect(0,0,1700,900,CREAM,10).poly([(0,0),(560,0),(470,160),(600,330),(500,520),(640,700),(560,900),(0,900)],(206,196,170))
    for x,y,s in ((120,250,1),(250,420,1.2),(380,230,.9),(200,650,1.1),(420,600,1),(90,480,.9),(330,800,1),(470,400,.8)): m.poly([(x-70*s,y+50*s),(x,y-60*s),(x+70*s,y+50*s)],GREY).poly([(x-22*s,y-21*s),(x,y-60*s),(x+22*s,y-21*s)],WHITE)
    return m.ell(1080,760,16,16,INK).text(1110,762,'DENVER',AN,60,INK,'lm').text(300,70,'ROCKY MOUNTAINS',AN,44,INK).text(1000,300,'Longmont',SI,42,INK,'rm').ell(1016,300,7,7,INK)
@card
def map_field():
    st=Show(sheet(NAVY,6)); m=mapbase().done(6); pl=airliner(190).done(3); fl=label('35 MILES',58,YEL,INK,AN)
    def f(fr,t):
        st.put(fr,m,960,540,-.6,1,1,1); q=ease(t,.4,3.2); x0,y0,x1,y1=1190,850,1160,395; d=ImageDraw.Draw(fr); N=int(22*q)
        for i in range(N): a=i/22; d.ellipse((x0+(x1-x0)*a-6,y0+(y1-y0)*a-6,x0+(x1-x0)*a+6,y0+(y1-y0)*a+6),fill=RED)
        st.put(fr,pl,x0+(x1-x0)*q,y0+(y1-y0)*q,-84,1,1 if t<3.3 else max(0,1-(t-3.3)*4),2)
        if t>3.3: r=34+10*math.sin(t*6); d.ellipse((x1-r,y1-r,x1+r,y1+r),fill=RED); d.ellipse((x1-16,y1-16,x1+16,y1+16),fill=YEL); st.put(fr,fl,1420,620,-3,1,drop(t,3.5),3)
    st.run('map_field',f)
@card
def map_mtn():
    st=Show(sheet(NAVY,6)); m=mapbase().done(6); pl=airliner(190).done(3); a_=label('WHERE IT CAME DOWN',44,RED,WHITE,AN); b_=label('WHERE HE HOPED IT WOULD BE',44,YEL,INK,AN)
    def f(fr,t):
        st.put(fr,m,960,540,-.6,1,1,1); d=ImageDraw.Draw(fr); d.ellipse((1135,370,1185,420),fill=RED); st.put(fr,a_,1440,395,0,1,1,3); q=ease(t,1.2,4.5)
        for i in range(int(26*q)): a=i/26; x=1160+(500-1160)*a; y=395+(300-395)*a-70*math.sin(a*3.1); d.ellipse((x-6,y-6,x+6,y+6),outline=INK,width=3)
        st.put(fr,pl,1160+(500-1160)*q,395-95*q-70*math.sin(q*3.1),0,-1 if 0 else 1,.55,2); st.put(fr,b_,560,505,0,1,drop(t,3.6),4)
    st.run('map_mtn',f)
def sky(name,bgn,pts,flash=None,dur=12,dark=.75):
    st=Show(plate(bgn,dark),dur,.6)
    def f(fr,t):
        for (x0,y0,x1,y1,a,b,r,c) in pts:
            q=(t-a)/(b-a)
            if 0<=q<=1.05:
                for k in range(6): u=max(0,q-k*.035); fr=glow(fr,x0+(x1-x0)*u,y0+(y1-y0)*u*u,r*(1-.13*k),c,(.95-.15*k)*(.85+.15*math.sin(t*31+k)))
        if flash:
            x,y,a,r=flash
            if t>a: q=t-a; fr=glow(fr,x,y,r*min(1,.25+q*3.2),(255,176,84),1.25*math.exp(-q*.55)); fr=glow(fr,x,y,r*.35,(255,236,190),1.2*math.exp(-q*.9))
        return fr
    st.run(name,f)
@card
def firesky(): sky('firesky','ranchnight_r2',[(1180,60,1000,560,.0,3.4,46,(255,150,60)),(1240,70,1420,520,.2,3.9,26,(255,200,120)),(1130,90,760,540,.3,3.7,20,(255,170,90))],(1010,590,3.4,420))
@card
def twolights(): sky('twolights','field',[(560,150,520,660,.3,4.6,20,(255,214,150)),(700,160,742,655,.5,4.7,14,(255,236,200))],(630,690,4.7,300))
@card
def headlights():
    st=Show(plate('beetrows',.42),12,5)
    def f(fr,t):
        j=math.sin(t*23)*9+math.sin(t*37)*5; n=np.asarray(fr.convert('RGB')).astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); z=np.zeros((H,W),np.float32)
        for cx in (760,1160): z+=np.exp(-((xx-cx-j*2)**2/(2*(90+(H-yy)*.42)**2)))*np.clip((yy-300+j)/620,0,1)*.95
        M=np.float32([[1+t*.02,0,-960*t*.02],[0,1+t*.02,-700*t*.02+j]]); base=cv2.warpAffine(n,M,(W,H),borderMode=cv2.BORDER_REFLECT); o=base*(.5+z[...,None]*3.0)+z[...,None]*np.array([46,40,24]); return Image.fromarray(o.clip(0,255).astype(np.uint8)).convert('RGBA')
    st.run('headlights',f)
@card
def torchtail():
    st=Show(plate('tail_n',1.0),12,2); base=np.asarray(plate('tail',1.0).convert('RGB')).astype(np.float32); dk=np.asarray(plate('tail_n',.55).convert('RGB')).astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def f(fr,t): x=420+ease(t,.2,3.4)*640+math.sin(t*3)*20; y=820-ease(t,.6,3.4)*420+math.cos(t*2.3)*16; g=np.exp(-(((xx-x)**2+(yy-y)**2)/(300**2)))[...,None]; return Image.fromarray((dk*(1-g)+base*np.array([1.05,.98,.84])*g).clip(0,255).astype(np.uint8)).convert('RGBA')
    st.run('torchtail',f)
@card
def rollcall():
    st=Show(sheet(NAVY,8)); pl=airliner(330).done(3); hd=label('AIRCRAFT IN THE AREA',60,NAVY,WHITE,AN); ok=label('ANSWERS',46,GREEN,WHITE,AN); no=label('FLIGHT 629',56,RED,WHITE,AN); P=[(420,360),(960,360),(1500,360),(420,620),(960,620),(1500,620)]; od=[0,2,3,1,5]
    def f(fr,t):
        st.put(fr,hd,960,130)
        for i,(x,y) in enumerate(P): k=od.index(i) if i in od else None; st.put(fr,pl,x,y,0,1,1 if k is not None or t<4.2 else .35+.3*(math.sin(t*5)>0),i); (st.put(fr,ok,x,y+95,-2,1,1,30+i) if k is not None and t>.6+k*.62 else None)
        if t>4.2: st.put(fr,no,960,715,2,1,1,9)
    st.run('rollcall',f)
@card
def grid():
    st=Show(plate('crashfield',1.0),12,.4); fl=Cut(60,90).line([(8,88),(8,4)],INK,5).poly([(10,4),(58,18),(10,34)],YEL).done(2); r=random.Random(5); P=[(r.randint(160,1780),r.randint(520,1010)) for _ in range(34)]
    def f(fr,t):
        d=ImageDraw.Draw(fr); q=ease(t,.1,2.2)
        for i in range(13): x=-200+i*200; X0=960+(x-960)*.42; d.line((X0,400,X0+(x-X0)*1.0*q*1.35,400+(H-400)*q),fill=YEL,width=4)
        for j in range(7): y=400+(H-400)*(j/6)**1.5; (d.line((0,y,W*min(1,q*1.5),y),fill=YEL,width=4) if q>j/8 else None)
        for i,(x,y) in enumerate(P):
            if t>2+i*.09: st.put(fr,fl,x,y-40*(1-drop(t,2+i*.09,.2)),0,.6+(y-480)/900,1,i)
    st.run('grid',f)
@card
def hold4():
    st=Show(sheet(SKY,9)); base=airliner(1560); k=1560/1300; 
    for i in range(4): x=(230+i*200)*k; base.rect(x,252*k,x+150*k,280*k,GREY,4).text(x+75*k,266*k,str(i+1),AN,30,WHITE)
    p=base.done(7); nm=label('HOLD No. 4',66,RED,WHITE,AN); ar=Cut(120,50).poly([(0,18),(74,18),(74,0),(120,25),(74,50),(74,32),(0,32)],RED).done(3); X,Y=960+((230+600+75)*k-780),540+(266-215)*k
    def f(fr,t):
        st.put(fr,p,960,540,0,1,1,1); a=drop(t,1.0)
        if t>1.0:
            g=glow(fr,X,Y,110+14*math.sin(t*9),(255,120,40),1.0); fr.paste(g)
            for i in range(8): an=i*45; e=(t*1.1)%1; st.put(fr,ar,X+math.cos(math.radians(an))*(120+70*e),Y-math.sin(math.radians(an))*(90+60*e),an,.8,(1-e)*a,3+i)
            st.put(fr,nm,X,880,-2,1,a,20)
    st.run('hold4',f)
@card
def frag():
    st=Show(sheet(CREAM,10)); P=[(40,60),(210,10),(430,48),(600,20),(640,210),(560,360),(600,470),(360,500),(210,440),(60,470),(10,300),(70,190)]; c=Cut(650,510).poly(P,RED).text(330,255,'HO',AN,300,(44,78,150)).done(7); sm=[Cut(160,130).poly([(r.randint(0,40),r.randint(0,30)),(r.randint(90,150),r.randint(0,40)),(r.randint(110,160),r.randint(70,130)),(r.randint(20,80),r.randint(80,130))],GREY).done(4) for r in map(random.Random,range(4))]; cap=label('OUR DRAWING',30); big=label('HOT SHOT',110,YEL,INK,AN)
    def f(fr,t):
        for i,s in enumerate(sm): st.put(fr,s,320+i*420,210+(i%2)*40-(1-drop(t,.1+i*.22))*500,i*23,1.25,1,i)
        e=drop(t,1.1,.35); st.put(fr,c,960,620,-6+(1-e)*30,.2+.8*e if t>1.1 else 0,1,9); (st.put(fr,big,1560,920,-4,1,1,12) if t>6.2 else None); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('frag',f)
def crowd44(name,mode):
    st=Show(sheet({'who':NAVY,'one':CREAM,'rest':NAVY}[mode],11)); a=man(150,CREAM if mode!='one' else NAVY); r_=man(150,RED); q_=label('?',90,YEL,INK,AN); P=[(200+(i%11)*152,250+(i//11)*190) for i in range(44)]; hi=27
    def f(fr,t):
        for i,(x,y) in enumerate(P):
            if mode=='who': k=int(t*5)%44; im=a; al=1; j=(k*17)%44; st.put(fr,r_ if i==j else a,x,y,0,1,min(1,max(0,t*3-i*.03)),i); continue
            if mode=='one': st.put(fr,r_ if i==hi else a,x,y,0,1,1 if i==hi else max(.10,1-max(0,t-.8-((i*13)%44)*.045)*2.2),i); continue
            st.put(fr,a if i!=hi else r_,x,y,0,1,1 if i!=hi else .12,i)
        if mode=='who': st.put(fr,q_,960,970,0,1.3,1,99)
    st.run(name,f)
@card
def who44(): crowd44('who44','who')
@card
def one44(): crowd44('one44','one')
@card
def rest43(): crowd44('rest43','rest')
@card
def cheques():
    st=Show(sheet(GREEN,12)); c=Cut(520,230).rect(0,0,520,230,CREAM,6).rect(0,0,520,40,SKY,6).text(30,90,'PAY TO THE ORDER OF  ________',MO,22,INK,'lm').text(490,90,'$100',AN,58,INK,'rm').text(30,150,'ONE HUNDRED DOLLARS',MO,26,INK,'lm').text(30,200,'BLANK CHEQUE, FILLED IN',BE,26,GREY,'lm').done(5); r=random.Random(3); P=[(r.randint(200,1720),r.randint(150,930),r.uniform(-28,28)) for _ in range(42)]; L={}
    def f(fr,t):
        k=min(42,int(max(0,t-.2)*13))
        for i in range(k): x,y,a=P[i]; st.put(fr,c,x,y,a,1,1,i)
        L.setdefault(k,label(f'{k} x $100',130,INK,YEL,AN)); st.put(fr,L[k],960,560,-2,1,1,99)
    st.run('cheques',f)
@card
def roadblock():
    st=Show(sheet((18,24,42),13),12,1.5); road=Cut(1920,620).poly([(860,0),(1060,0),(1820,620),(100,620)],(48,50,60)).done(0,0); bar=Cut(1080,70).rect(0,0,1080,70,WHITE,6)
    for i in range(0,1080,120): bar.poly([(i,0),(i+60,0),(i+20,70),(i-40,70)] if i else [(0,0),(60,0),(20,70),(0,70)],RED)
    bar=bar.done(4); sg=Cut(360,150).rect(0,0,360,150,YEL,10).text(180,78,'STOP',AN,110).done(6); cr=Cut(360,230).rect(0,90,360,200,RED,30).poly([(50,95),(95,10),(265,10),(310,95)],RED).poly([(78,90),(110,26),(250,26),(282,90)],SKY).rect(20,110,90,150,YEL,14).rect(270,110,340,150,YEL,14).rect(40,196,100,230,INK,8).rect(260,196,320,230,INK,8).done(4)
    def f(fr,t):
        st._p(fr,road,-40,420); st.put(fr,cr,960,500+60*t,0,.28+.30*min(3.2,t)**1.25,1,3); y=640 if t<3 else 640; st.put(fr,bar,960,y,0 if t<3.1 else (t-3.1)*70,1,1 if t<3.1 else max(0,1.6-(t-3.1)*2),1); st.put(fr,sg,960,y-130,0 if t<3.1 else -(t-3.1)*160,1,1 if t<3.1 else max(0,1.6-(t-3.1)*2),2)
        k=.28+.30*min(3.2,t)**1.25; fr=glow(fr,960-125*k,500+60*t+20*k,80*k,(255,236,170),.9); fr=glow(fr,960+125*k,500+60*t+20*k,80*k,(255,236,170),.9)
        for a,x in ((3.6,240),(3.9,1700),(4.15,300),(4.5,1640),(4.7,210)):
            if 0<t-a<.14: fr=glow(fr,x,560,90,(255,220,150),1.4)
        return fr
    st.run('roadblock',f)
@card
def gift():
    st=Show(sheet((196,60,46),14)); p=parcel(700,520)
    def f(fr,t): e=drop(t,.1,.4); st.put(fr,p,960,560-(1-e)*640,-4+(1-e)*16,1+.014*t,1,1)
    st.run('gift',f)
@card
def giftcase():
    st=Show(sheet(CREAM,15)); b=bag(900); p=parcel(300,220)
    def f(fr,t): q=ease(t,.5,2.2); (st.put(fr,p,420+540*q,180+420*q,-8+10*q,1-.25*q,1 if q<.96 else 0,2)); st.put(fr,b,1000,450,0,1+(.02 if 2.2<t<2.5 else 0),1,1); (st.put(fr,p,420+540*q,180+420*q,-8+10*q,1-.25*q,1,2) if q<.5 else None)
    st.run('giftcase',f)
@card
def stories():
    st=Show(sheet((196,60,46),14)); p=parcel(560,420); T=(('1','HE NEVER BOUGHT IT',.2),('2','HE BOUGHT IT, AND NEVER PACKED IT',1.3),('3','HE PACKED IT. IT WAS STOLEN',2.4)); L=[label(f'{n}   {s}',74,CREAM,INK,AN) for n,s,_ in T]
    def f(fr,t):
        st.put(fr,p,400,560,-5,1,1,1)
        for i,(n,s,a) in enumerate(T):
            if t>a: st.put(fr,L[i],760+L[i].width/2-40+(1-drop(t,a,.3))*900,330+i*210,(-1,1,-.6)[i],1,1,3+i)
    st.run('stories',f)
def one_story(name,k,txt):
    st=Show(sheet((196,60,46),14)); p=parcel(620,470); n=label(f'STORY {k}',96,YEL,INK,AN); s=label(txt,84,CREAM,INK,AN); x=Cut(620,470).line([(30,30),(590,440)],INK,34).line([(590,30),(30,440)],INK,34).done(4)
    def f(fr,t): st.put(fr,p,620,540,-4,1,1,1); (st.put(fr,x,620,540,-4,1+.4*(1-drop(t,.9,.16)),1,2) if t>.9 and k!=3 else None); st.put(fr,n,1400,400,-2,1,1,3); st.put(fr,s,1370,600,1,1,drop(t,.35,.3),4)
    st.run(name,f)
@card
def story1(): one_story('story1',1,'NEVER BOUGHT IT')
@card
def story2(): one_story('story2',2,'NEVER PACKED IT')
@card
def story3(): one_story('story3',3,'STOLEN GOODS')
@card
def fromus():
    st=Show(sheet((196,60,46),14)); p=parcel(1500,1100,False); c=Cut(760,300).rect(0,0,760,300,CREAM,10).done(6); T='From us'; f_=F(SI,210)
    def f(fr,t):
        st.put(fr,p,1100,700,-3,1,1,1); st.put(fr,c,760,420,-3,1,1,2); k=int(ease(t,.5,2.6)*len(T)+.01); im=Image.new('RGBA',(760,300),(0,0,0,0)); ImageDraw.Draw(im).text((60,20),T[:k],font=f_,fill=NAVY); st.put(fr,im,760,420,-3,1,1,2)
    st.run('fromus',f)
@card
def chest():
    st=Show(plate('corridor',.35,14)); b=Cut(900,360).rect(0,0,900,360,BROWN,10).rect(0,0,900,26,(112,64,30),6)
    for y in (110,200,290): b.line([(10,y),(890,y)],(128,76,38),4)
    b=b.rect(410,10,490,90,YEL,8).done(6); lid=Cut(940,150).poly([(30,150),(0,0),(940,0),(910,150)],(168,106,58)).done(6); pol=Cut(520,330).rect(0,0,520,330,CREAM,6).rect(0,0,520,60,NAVY,6).text(260,32,'AIR TRIP POLICY',AN,40,WHITE).text(260,150,'$37,500',AN,110,RED).text(260,260,'JACK G. GRAHAM',MO,32).done(5); cap=label('OUR DRAWING',30)
    def f(fr,t): st.put(fr,lid,960,560-170*ease(t,.1,.9),0,1,1,1); q=ease(t,1.4,2.8); st.put(fr,pol,960,800-430*q,-5*q,1+.14*q,1 if t>1.2 else 0,2); st.put(fr,b,960,800,0,1,1,3); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('chest',f)
@card
def shells():
    st=Show(sheet(GREY,16)); s=Cut(70,220).rect(0,0,70,170,RED,10).rect(0,150,70,220,YEL,6).ell(35,206,14,8,BROWN).done(4); r=random.Random(8); P=[(260+(i%9)*175+r.randint(-26,26),300+(i//9)*240+r.randint(-26,26),r.uniform(-60,60)) for i in range(27)]; dr=[Cut(1000,1100).rect(0,0,1000,1100,(92,98,104),0).rect(900 if k==0 else 60,480,940 if k==0 else 100,640,INK,10).done(0,.7) for k in (0,1)]
    def f(fr,t):
        for i,(x,y,a) in enumerate(P): st.put(fr,s,x,y,a,1,1,i)
        q=ease(t,.2,1.3); st.put(fr,dr[0],460-1000*q,540,0,1,1,90); st.put(fr,dr[1],1460+1000*q,540,0,1,1,91)
    st.run('shells',f)
@card
def wire():
    st=Show(sheet((186,160,118),17)); pk=Cut(760,620).poly([(0,0),(760,0),(760,500),(380,620),(0,500)],(168,140,98)).line([(16,70),(744,70)],(134,108,72),6).line([(16,16),(16,490),(380,600),(744,490),(744,16)],(134,108,72),5).done(0,.7); co=Cut(520,520)
    for i in range(7): z=230-i*17; co.dr.ellipse([*co.P([(260-z,260-z*.55)])[0],*co.P([(260+z,260+z*.55)])[0]],outline=YEL,width=20)
    co=co.line([(480,250),(510,120),(440,20)],YEL,10).line([(440,20),(428,4)],BROWN,8).done(3); cap=label('OUR DRAWING',30)
    def f(fr,t): q=ease(t,.6,2.0); st.put(fr,co,960,640-330*q,-8+12*q,1.05,1,2); st.put(fr,pk,960,760,0,1,1,1); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('wire',f)
@card
def water():
    st=Show(sheet((52,40,32),18),12,.4); g=Cut(300,460).poly([(0,0),(300,0),(262,460),(38,460)],(206,224,232,120)).poly([(14,120),(286,120),(258,450),(42,450)],(150,190,210,190)).poly([(30,10),(60,10),(84,440),(62,440)],(255,255,255,120)).done(3,.5); tb=Cut(1900,300).rect(0,0,1900,300,(104,68,42)).done(0,.6)
    def f(fr,t): st.put(fr,tb,960,980,0,1,1,1); st.put(fr,g,960,620,0,1+.02*t,1,2); e=Cut(290,40).ell(145,20,134+2*math.sin(t*5),11+2*math.sin(t*5+1),(196,222,234,255)).done(0,0); st.put(fr,e,960,510-.0*t,0,1+.02*t,.9,3); return glow(fr,960,200,520,(70,52,26),.9)
    st.run('water',f)
@card
def drivein(): drive("drivein",99)
@card
def blast(): drive("blast",4.15)
def drive(nm,A):
    st=Show(sheet((30,36,62),19)); b=Cut(1100,420).rect(0,60,1100,420,CREAM,6).poly([(-20,60),(40,0),(1060,0),(1120,60)],RED); [b.rect(60+i*205,130,230+i*205,330,YEL,4) for i in range(5)]; b=b.done(6); sg=Cut(460,200).rect(0,0,460,200,YEL,20).text(230,70,'CROWN-A',AN,90).text(230,154,'DRIVE-IN',BE,62).done(6); r=random.Random(4); G=[(Cut(50,50).poly([(r.randint(0,15),r.randint(0,15)),(r.randint(30,50),r.randint(0,20)),(r.randint(10,50),r.randint(30,50))],SKY).done(1),r.uniform(0,6.28),r.uniform(260,1100),r.randint(360,1560)) for _ in range(46)]; cap=label('OUR DRAWING',30); sm=Cut(1100,420); [sm.poly([(60+i*205,130),(110+i*205,150),(150+i*205,130),(200+i*205,160),(230+i*205,130),(222+i*205,240),(230+i*205,330),(150+i*205,310),(90+i*205,330),(70+i*205,250)],(18,18,24)) for i in range(5)]; sm=sm.done(0,0); dk=Cut(1100,420); [dk.rect(60+i*205,130,230+i*205,330,(60,62,80),4) for i in range(5)]; dk=dk.done(0,0)
    def f(fr,t):
        st.put(fr,sg,960,330,0,1,1,2); st.put(fr,b,960,700,0,1+(.03*math.exp(-(t-A)*3) if t>A else 0),1,1)
        if A<50: st.put(fr,dk,960,700,0,1,1,1)
        if t>A:
            st.put(fr,sm,960,700,0,1,1,1)
            q=t-A
            for i in range(5): fr=glow(fr,960-410+i*205,700,120+80*min(1,q*4),(255,150,50),1.5*math.exp(-q*.9))
            for g,a,v,x in G: st.put(fr,g,x+math.cos(a)*v*q,690-abs(math.sin(a))*v*q+420*q*q,q*400,1,1 if q<1.8 else 0,0)
        st.put(fr,cap,1770,1030,0,1,.8); return fr
    st.run(nm,f)
@card
def train(): rail("train",0,.47)
@card
def train2(): rail("train2",4.3,2.6)
def rail(nm,T0,sp):
    st=Show(sheet((22,28,48),20),12,1.6); rl=Cut(1920,560).poly([(900,0),(1020,0),(1700,560),(220,560)],(60,52,46)).done(0,0); d=ImageDraw.Draw(rl)
    for i in range(14): y=40+int(520*(i/13)**1.7); w=70+int(700*(i/13)**1.7); d.line((1000-w,y+40,1000+w,y+40),fill=(98,76,56),width=6+i)
    d.line((960,40,420,600),fill=(200,204,210),width=9); d.line((1040,40,1580,600),fill=(200,204,210),width=9); tk=truck(); lo=Cut(300,330).rect(40,40,260,300,INK,20).ell(150,120,80,80,(70,74,84)).ell(150,120,34,34,YEL).poly([(30,300),(270,300),(300,330),(0,330)],GREY).done(0,0)
    def f(fr,t):
        t=min(9.0,t*sp+T0); st._p(fr,rl,-40,420); k=.16+.055*t**1.75; y=470+t*t*2.2; st.put(fr,lo,960,y,math.sin(t*20)*.6,k*1.5,1,1); st.put(fr,tk,980,800,math.sin(t*26)*.4,1.15,1,2); return glow(fr,960,y-35*k*1.5,70+95*k,(255,240,190),1.15)
    st.run(nm,f)
@card
def lineup():
    st=Show(sheet((206,200,186),21)); d=ImageDraw.Draw(st.bg); [d.line((0,180+i*110,W,180+i*110),fill=(160,154,140),width=3) for i in range(7)]; a=man(640,NAVY); b=man(640,RED); ar=Cut(130,170).poly([(40,0),(90,0),(90,90),(130,90),(65,170),(0,90),(40,90)],YEL).done(5)
    def f(fr,t):
        for i in range(6): st.put(fr,b if i==3 and t>3.4 else a,260+i*280,640,0,1,1,i)
        x=260+280*min(3,max(0,(t-.4)*1.05)) if t<3.4 else 1100; st.put(fr,ar,x,190+10*math.sin(t*6),0,1,1,9)
    st.run('lineup',f)
def dial(st,fr,left,sc=1,x=960,y=540):
    R=330; c=Cut(2*R,2*R).ell(R,R,R,R,INK).ell(R,R,R*.93,R*.93,CREAM); a0=-90; a1=-90+360*left/90
    if left>0: c.dr.pieslice([*c.P([(R*.16,R*.16)])[0],*c.P([(R*1.84,R*1.84)])[0]],a0,a1,fill=RED)
    for i in range(18): a=math.radians(i*20); c.line([(R+math.sin(a)*R*.9,R-math.cos(a)*R*.9),(R+math.sin(a)*R*.80,R-math.cos(a)*R*.80)],INK,7)
    c.ell(R,R,R*.42,R*.42,CREAM).text(R,R-10,str(int(round(left))),AN,150).text(R,R+84,'MINUTES',BE,46); st.put(fr,c.done(0,.6),x,y,0,sc,1,1)
@card
def timer():
    st=Show(sheet(NAVY,22))
    def f(fr,t): dial(st,fr,90*ease(t,.2,1.6) if t<2.4 else 90-(t-2.4)*.25)
    st.run('timer',f)
@card
def timer_run():
    st=Show(plate('denver',.34,4))
    def f(fr,t): dial(st,fr,88-ease(t,0,7)*40,1)
    st.run('timer_run',f)
@card
def timer_gate():
    st=Show(plate('field',.5,4))
    def f(fr,t): dial(st,fr,13-t*.25,1)
    st.run('timer_gate',f)
@card
def carboot():
    st=Show(sheet((24,30,54),23),12,1.2); c=car((58,84,110)); 
    for x in (168,232,318,378): c.ell(x,62,15,17,INK).rect(x-20,76,x+20,92,INK,8)
    c=c.done(4); b=Cut(150,104).line([(50,24),(50,4),(100,4),(100,24)],(80,48,30),8).rect(0,20,150,104,BROWN,14).rect(34,20,44,104,GREEN).rect(106,20,116,104,GREEN).done(4); road=Cut(1920,240).rect(0,0,1920,240,(48,50,60)).done(0,0); ln=[Cut(120,14).rect(0,0,120,14,YEL).done(0,0)]; bl=[Cut(r.randint(120,260),r.randint(200,520)).rect(0,0,260,520,(38,46,78)).done(0,0) for r in map(random.Random,range(9))]
    def f(fr,t):
        for i,q in enumerate(bl): st._p(fr,q,int((i*260-t*120)%2340-300),780-q.height+40)
        st._p(fr,road,-40,780)
        for i in range(8): st._p(fr,ln[0],int((i*280-t*620)%2240-200),890)
        fr=glow(fr,1300,800,170,(255,236,170),.7); st.put(fr,c,960,740+4*math.sin(t*9),0,1.5,1,1); fr=glow(fr,600,735,85+12*math.sin(t*6),(255,70,30),1.0); st.put(fr,b,600,735+4*math.sin(t*9),0,1,1,2); return fr
    st.run('carboot',f)
@card
def pony():
    st=Show(sheet((214,222,226),24)); p=Cut(640,520).poly([(120,190),(430,180),(470,70),(540,40),(600,110),(560,150),(520,140),(500,300),(480,330),(478,500),(440,500),(430,330),(190,335),(176,500),(138,500),(130,320),(96,260),(60,330),(40,310),(84,200)],BROWN).poly([(430,180),(455,70),(520,38),(470,120),(450,200)],INK).poly([(120,192),(84,200),(30,320),(60,340),(110,250)],INK).ell(556,92,7,7,INK).done(6); m=man(300,NAVY); sn=[(r.randint(0,W),r.randint(0,H),r.randint(4,10),r.uniform(30,80)) for r in map(random.Random,range(120))]; gr=Cut(1920,260).rect(0,0,1920,260,WHITE).done(0,.3); rb=Cut(160,110).poly([(80,50),(0,0),(0,100)],RED).poly([(80,50),(160,0),(160,100)],RED).ell(80,50,20,20,RED).done(3)
    def f(fr,t):
        st._p(fr,gr,-40,800); st.put(fr,p,1060,650,0,1,1,1); st.put(fr,rb,1400,590,0,.8,1,3); st.put(fr,m,620+(0 if t<7 else -min(420,(t-7)*200)),740,0,1,1,2); d=ImageDraw.Draw(fr)
        for x,y,r,v in sn: yy=(y+v*t)%H; d.ellipse((x-r/2,yy-r/2,x+r/2,yy+r/2),fill=WHITE)
    st.run('pony',f)
@card
def ponyalone():
    st=Show(sheet((196,206,214),24)); p=Cut(640,520).poly([(120,190),(430,180),(470,70),(540,40),(600,110),(560,150),(520,140),(500,300),(480,330),(478,500),(440,500),(430,330),(190,335),(176,500),(138,500),(130,320),(96,260),(60,330),(40,310),(84,200)],BROWN).poly([(430,180),(455,70),(520,38),(470,120),(450,200)],INK).poly([(120,192),(84,200),(30,320),(60,340),(110,250)],INK).ell(556,92,7,7,INK).done(6); sn=[(r.randint(0,W),r.randint(0,H),r.randint(4,10),r.uniform(20,60)) for r in map(random.Random,range(120))]; gr=Cut(1920,260).rect(0,0,1920,260,WHITE).done(0,.3)
    def f(fr,t):
        st._p(fr,gr,-40,800); st.put(fr,p,1060,650,0,1-.012*t,1,1); d=ImageDraw.Draw(fr)
        for x,y,r,v in sn: yy=(y+v*t)%H; d.ellipse((x-r/2,yy-r/2,x+r/2,yy+r/2),fill=WHITE)
    st.run('ponyalone',f)
@card
def lawbook():
    st=Show(sheet((70,24,26),25)); b=Cut(1300,820).rect(0,0,640,820,CREAM,10).rect(660,0,1300,820,CREAM,10).rect(636,0,664,820,(206,196,170)).text(320,90,'FEDERAL LAW, 1955',AN,62).text(980,90,'AIRCRAFT',AN,62)
    for i in range(12): b.rect(60,170+i*50,560 if i%4!=3 else 380,182+i*50,(190,180,156))
    b=b.done(7); a=label('BOMBING AN AIRLINER',70,CREAM,INK,AN); n=label('NO SUCH LAW',100,RED,WHITE,AN)
    def f(fr,t): st.put(fr,b,960,540,0,1,1,1); st.put(fr,a,1290,420,0,.82,drop(t,.5),2); (st.put(fr,n,1290,600,-6,1+.7*(1-drop(t,1.5,.15)),1,3) if t>1.5 else None)
    st.run('lawbook',f)
@card
def cellwin():
    st=Show(sheet((34,36,44),26),12,.4); w=Cut(360,420).rect(0,0,360,420,(132,156,182),6).rect(70,0,92,420,INK).rect(168,0,190,420,INK).rect(266,0,288,420,INK).done(0,.4)
    def f(fr,t): st.put(fr,w,960,360,0,1,1,1); n=np.asarray(fr.convert('RGB')).astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(yy-570)/510; m=((abs(xx-960-u*120)<(180+u*150))&(yy>575)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),22)*np.clip(1-u*.7,0,1)*.28; return Image.fromarray((n+m[...,None]*np.array([150,176,200])).clip(0,255).astype(np.uint8)).convert('RGBA')
    st.run('cellwin',f)
@card
def paperpen():
    st=Show(sheet((58,62,74),27)); p=Cut(1180,760).rect(0,0,1180,760,CREAM,6); T=['"I accept the verdict of the jury','and desire that it be carried out','with all convenient speed."']; cap=label('FROM THE AFFIDAVIT · EVENING STAR, 7 MAY 1956',34); p=p.done(7); ims=[Cut(1080,80).text(20,40,s,MO,46,INK,'lm').done(0,0) for s in T]
    def f(fr,t):
        st.put(fr,p,960,510,-1,1,1,1)
        for i,s in enumerate(ims):
            q=min(1,max(0,(t-.2-i*1.5)/1.4)); (st._p(fr,s.crop((0,0,max(1,int(s.width*q)),s.height)),410,250+i*120) if q>0 else None)
        st.put(fr,cap,960,1000,0,1,.9)
    st.run('paperpen',f)
@card
def stone():
    st=Show(sheet((96,112,104),28)); s=Cut(900,820).poly([(0,820),(0,120),(120,0),(780,0),(900,120),(900,820)],(92,94,100)).text(450,210,'FLIGHT 629',AN,84,CREAM)
    for i in range(44): x=90+(i%4)*190; y=300+(i//4)*44; s.rect(x,y,x+150,y+14,(168,170,174),3)
    pl=airliner(300,(150,152,158)); s=s.done(8); pl=pl.done(0,.2); cap=label('OUR DRAWING · THE STONE CARRIES 44 NAMES',32)
    def f(fr,t): st.put(fr,s,960,600,0,1+.01*t,1,1); st.put(fr,pl,960,270,0,1+.01*t,1,1); st.put(fr,cap,1590,1030,0,1,.85)
    st.run('stone',f)
@card
def wanted():
    st=Show(sheet((176,150,112),29)); p=Cut(760,900).rect(0,0,760,900,CREAM,4).text(380,110,'MOST WANTED',AN,112,RED).text(380,210,'DENVER DISTRICT ATTORNEY',BE,50).rect(60,260,700,268,INK).text(380,360,'JACK GILBERT GRAHAM',AN,70).text(380,470,'AGE 19',BE,80).text(380,590,'FORGERY',AN,140).text(380,740,'1951',AN,120,RED).done(7); cap=label('OUR CARD · FACTS FROM THE FBI FILE',32)
    def f(fr,t): e=drop(t,.0,.25); st.put(fr,p,960,540,-3,1+.5*(1-e),e,1); st.put(fr,cap,1640,1030,0,1,.85)
    st.run('wanted',f)
@card
def quarter():
    st=Show(sheet(NAVY,4)); a=label('10 YEARS',170,RED,WHITE,AN); b=label('44 DEATHS',170,CREAM,INK,AN)
    def f(fr,t): st.put(fr,b,960,390,-2,1+.5*(1-drop(t,.2,.16)) if t>.2 else 0,1,1); (st.put(fr,a,960,690,2,1+.5*(1-drop(t,1.6,.16)),1,2) if t>1.6 else None)
    st.run('quarter',f)
@card
def tagq():
    st=Show(sheet(SKY,2)); b=bag(880); q=label('?',330,YEL,INK,AN)
    def f(fr,t): st.put(fr,b,780,450,0,1+.012*t,1,1); st.put(fr,q,1470,560,5,1+.5*(1-drop(t,.15,.16)),1,2)
    st.run('tagq',f)
@card
def firesky2(): sky('firesky2','ranchnight',[(900,40,880,560,-2.0,.9,60,(255,150,60)),(960,60,1130,540,-1.8,1.1,30,(255,200,120))],(880,600,.9,520))
def bigword(name,txt,bg,z=300,sub=None):
    st=Show(sheet(bg,30)); w=label(txt,z,YEL,INK,AN); k=label(sub,60,INK,WHITE,AN) if sub else None
    def f(fr,t): st.put(fr,w,960,520,-2,1+.6*(1-drop(t,0,.16)),1,1); (st.put(fr,k,960,820,1,1,drop(t,.6),2) if k else None)
    st.run(name,f)
@card
def big_dynamite(): bigword('big_dynamite','DYNAMITE',(60,26,24))
@card
def big_thatisit(): bigword('big_thatisit','"THAT IS IT."',NAVY,280,'HEARSAY, AS THE FBI NOTED IT')
def phone(): return Cut(620,420).poly([(120,400),(500,400),(440,190),(180,190)],INK).rect(40,60,580,130,INK,34).ell(90,140,70,52,INK).ell(530,140,70,52,INK).ell(310,290,92,92,GREY).ell(310,290,34,34,CREAM)
@card
def phone_night():
    st=Show(sheet((26,32,54),31)); p=phone(); [p.ell(310+math.cos(k*.55)*64,290+math.sin(k*.55)*64,13,13,INK) for k in range(10)]; p=p.done(6); a=label('11:00 PM',84,YEL,INK,AN)
    def f(fr,t): r=abs(math.sin(t*16))*5*((t%1.6)<.7); st.put(fr,p,960,580,r*.6,1.1,1,1); st.put(fr,a,960,930,0,1,1,2); return glow(fr,960,300,420,(60,50,30),.9)
    st.run('phone_night',f)
@card
def phone_desk():
    st=Show(sheet((64,46,34),32)); p=phone(); [p.ell(310+math.cos(k*.55)*64,290+math.sin(k*.55)*64,13,13,INK) for k in range(10)]; p=p.done(6)
    def f(fr,t): st.put(fr,p,960,600,0,1.15+.012*t,1,1); return glow(fr,960,260,460,(84,62,30),1.0)
    st.run('phone_desk',f)
@card
def emptyspace():
    st=Show(plate('wreck_b',.6,2)); 
    def f(fr,t):
        d=ImageDraw.Draw(fr); q=ease(t,.1,1.4); P=[(620,330),(1300,330),(1300,800),(620,800),(620,330)]; L=[math.dist(P[i],P[i+1]) for i in range(4)]; k=sum(L)*q
        for i in range(4):
            m=min(L[i],max(0,k)); k-=L[i]; n=int(m//34)
            for j in range(n):
                if j%2==0: a=j*34/L[i]; b=min(1,(j+1)*34/L[i]); d.line((P[i][0]+(P[i+1][0]-P[i][0])*a,P[i][1]+(P[i+1][1]-P[i][1])*a,P[i][0]+(P[i+1][0]-P[i][0])*b,P[i][1]+(P[i+1][1]-P[i][1])*b),fill=YEL,width=9)
        st.put(fr,lb,960,565,-2,1,drop(t,1.5),2)
    lb=label('D. E. KING: ALMOST NOTHING',62,YEL,INK,AN); st.run('emptyspace',f)
@card
def handbag():
    st=Show(sheet((190,172,140),33)); b=Cut(700,560).poly([(60,200),(640,200),(700,560),(0,560)],(92,40,52)).line([(180,206),(200,60),(350,14),(500,60),(520,206)],(70,28,40),24).rect(310,186,390,240,YEL,10).done(6); cs=[Cut(300,210).rect(0,0,300,210,CREAM).rect(20,20,280,44,INK).rect(20,64,150,74,GREY).rect(20,88,150,98,GREY).rect(20,112,150,122,GREY).rect(165,64,280,180,GREY).rect(20,136,150,146,GREY).rect(20,160,150,170,GREY).done(3) for _ in range(4)]
    def f(fr,t):
        for i,c in enumerate(cs): q=ease(t,.3+i*.3,1.3+i*.3); st.put(fr,c,960+(i-1.5)*360*q,640-330*q+abs(i-1.5)*50*q,(i-1.5)*-9*q,.6+.4*q,1 if t>.3+i*.3 else 0,2+i)
        st.put(fr,b,960,760,0,1,1,1)
    st.run('handbag',f)
@card
def car_day():
    st=Show(sheet((232,196,120),34),12,1.2); c=Cut(560,210).rect(0,90,560,165,RED,26).poly([(300,95),(345,30),(360,30),(330,95)],SKY).ell(250,80,17,19,INK).rect(222,92,280,110,INK,8).ell(115,166,40,40,INK).ell(115,166,16,16,GREY).ell(440,166,40,40,INK).ell(440,166,16,16,GREY).done(5); road=Cut(1920,240).rect(0,0,1920,240,(84,84,88)).done(0,0); ln=Cut(120,14).rect(0,0,120,14,YEL).done(0,0); hl=[Cut(900,260).poly([(0,260),(300,40),(520,110),(700,20),(900,260)],(196,140,84)).done(0,0),Cut(700,180).poly([(0,180),(260,20),(480,70),(700,180)],(176,120,72)).done(0,0)]
    def f(fr,t):
        for i in range(4): st._p(fr,hl[i%2],int((i*700-t*70)%2800-800),560+(i%2)*70)
        st._p(fr,road,-40,780); [st._p(fr,ln,int((i*280-t*700)%2240-200),890) for i in range(8)]; st.put(fr,c,700+90*t,735+4*math.sin(t*11),0,1.3,1,1)
    st.run('car_day',f)
@card
def flash():
    st=Show(sheet((18,24,42),13)); cr=Cut(620,330).rect(0,90,620,330,BROWN,6)
    for x in (70,190,310,430,550): cr.rect(x-26,10,x+26,110,(70,110,80),8).rect(x-11,-26,x+11,20,(70,110,80),4)
    for y in (160,240): cr.line([(0,y),(620,y)],(110,64,32),6)
    cr=cr.text(310,205,'WHISKEY',AN,90,CREAM).done(6)
    def f(fr,t): st.put(fr,cr,960,620,0,1.1,1,1); x=960+math.sin(t*1.6)*240; return glow(fr,x,560,330,(130,112,70),.9)
    st.run('flash',f)
@card
def probation():
    st=Show(sheet(CREAM,35)); a=label('FIVE YEARS OF PROBATION',120,INK,YEL,AN); ys=[label(str(1951+i),90,GREY if i<4 else RED,WHITE,AN) for i in range(5)]
    def f(fr,t): st.put(fr,a,960,400,-1,1,1,1); [st.put(fr,y,480+i*240,650,0,1+.3*(1-drop(t,.5+i*.5,.2)),1,2+i) for i,y in enumerate(ys) if t>.5+i*.5]
    st.run('probation',f)
def toolset():
    c=Cut(900,520).rect(0,0,900,520,(228,220,200),14).rect(20,20,880,500,NAVY,10)
    for i in range(7): x=90+i*95; c.rect(x-9,90,x+9,250,GREY,4).rect(x-16,240,x+16,430,BROWN,10).poly([(x-9,92),(x+9,92),(x,50)],GREY)
    return c.ell(800,250,46,60,CREAM).line([(800,300),(770,205)],(214,180,150),5).line([(800,300),(800,195)],(214,180,150),5).line([(800,300),(830,205)],(214,180,150),5).done(6)
@card
def tools():
    st=Show(sheet((196,60,46),14)); k=toolset()
    def f(fr,t): st.put(fr,k,960,540,-2,1+.012*t,1,1)
    st.run('tools',f)
@card
def toolsx():
    st=Show(sheet((196,60,46),14)); k=toolset(); x=Cut(900,520).line([(40,40),(860,480)],INK,44).line([(860,40),(40,480)],INK,44).done(5)
    def f(fr,t): st.put(fr,k,960,540,-2,1,1,1); (st.put(fr,x,960,540,0,1+.5*(1-drop(t,.5,.16)),1,2) if t>.5 else None)
    st.run('toolsx',f)
def house(lit,sky_):
    st=Show(sheet(sky_,36)); h=Cut(1100,520).poly([(-20,210),(550,10),(1120,210)],(92,44,40)).rect(40,200,1060,520,(206,190,160) if lit=='day' else (70,74,98)); W_=[(130,270),(330,270),(700,270),(900,270)]; on=(255,222,120) if lit!='day' else SKY
    for x,y in W_: h.rect(x,y,x+110,y+120,on if lit!='day' else SKY,3).line([(x+55,y),(x+55,y+120)],INK,5).line([(x,y+60),(x+110,y+60)],INK,5)
    return st,h.rect(510,290,610,520,(110,52,40),4).done(6)
@card
def house_night():
    st,h=house('night',(20,26,50)); a=label('THE GRAHAM HOUSE  ·  9:16 PM',52,YEL,INK,AN)
    def f(fr,t): st.put(fr,h,960,640,0,1.05,1,1); st.put(fr,a,960,985); x=300+t*190; return glow(fr,x,760,110,(255,240,190),.8)
    st.run('house_night',f)
@card
def house_night2():
    st,h=house('night',(20,26,50)); 
    def f(fr,t): st.put(fr,h,960,620,0,1.5+.01*t,1,1); k=int(t*.8)%4; x=(345,645,1215,1515)[k] if 0 else 960+((185,385,755,955)[k]-550)*1.5; return glow(fr,x,625+math.sin(t*3)*30,90,(255,250,220),.9)
    st.run('house_night2',f)
@card
def house_day():
    st,h=house('day',SKY); c=car((196,170,90)).ell(232,62,15,17,INK).ell(318,62,15,17,INK).ell(372,70,10,12,INK).done(5); rd=Cut(1920,150).rect(0,0,1920,150,(96,98,104)).done(0,0); a=label('5:15 PM',70,YEL,INK,AN)
    def f(fr,t): st.put(fr,h,960,600,0,1,1,1); st._p(fr,rd,-40,880); st.put(fr,c,760+190*max(0,t-.8)**1.5,880,0,1.1,1,2); st.put(fr,a,300,160,-3,1,1,3)
    st.run('house_day',f)
@card
def house_day2():
    st,h=house('day',(132,160,190)); c=car((58,84,110)).done(5); b=bag(330); rd=Cut(1920,150).rect(0,0,1920,150,(96,98,104)).done(0,0); m=man(330,NAVY)
    def f(fr,t): st.put(fr,h,960,600,0,1,1,1); st._p(fr,rd,-40,880); st.put(fr,c,560,880,0,1.1,1,2); x=1180-90*min(4,t); st.put(fr,m,x,800,0,1,1,3)
    st.run('house_day2',f)
@card
def bar():
    st=Show(sheet((44,28,24),37)); ct=Cut(1920,300).rect(0,0,1920,300,(112,64,36)).rect(0,0,1920,34,(150,92,52)).done(0,.6); a,b=man(760,(28,30,44)),man(760,(28,30,44)); n=Cut(330,250).rect(0,0,330,250,CREAM).rect(20,20,310,60,INK).rect(20,80,150,92,GREY).rect(20,106,150,118,GREY).rect(20,132,150,144,GREY).rect(170,80,310,220,GREY).done(3); gl=Cut(80,150).poly([(0,0),(80,0),(70,150),(10,150)],(226,168,54)).rect(0,0,80,30,CREAM).done(3)
    def f(fr,t): st.put(fr,a,700,640,0,1,1,1); st.put(fr,b,1230,640+3*math.sin(t*3),0,1,1,2); st._p(fr,ct,-40,800); st.put(fr,n,720,770,-6,1,1,3); st.put(fr,gl,980,740,0,1,1,4); st.put(fr,gl,1420,740,0,1,1,5); return glow(fr,960,120,420,(120,80,36),1.0)
    st.run('bar',f)
@card
def store():
    st=Show(sheet((150,128,96),38)); bx=Cut(760,430).rect(0,0,760,430,BROWN,6).text(380,150,'DYNAMITE',AN,140,INK).text(380,290,'HANDLE WITH CARE',BE,70,INK); [bx.line([(0,y),(760,y)],(110,64,32),6) for y in (70,360)]; bx=bx.done(6); c=Cut(1920,240).rect(0,0,1920,240,(90,60,40)).done(0,.6); cap=label('OUR DRAWING',30)
    def f(fr,t): st._p(fr,c,-40,830); st.put(fr,bx,960,620,0,1+.012*t,1,1); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('store',f)
@card
def clock_515(): clk('clock_515',5,0,5,15,.1,1.6,bgc=SKY,note='NOVEMBER 1, 1955')
@card
def giftcase2():
    st=Show(sheet((38,30,30),15)); b=bag(900)
    def f(fr,t): st.put(fr,b,960,500,0,1+.012*t,1,1); return glow(fr,960,640,190+16*math.sin(t*6.3),(200,50,20),.75)
    st.run('giftcase2',f)
@card
def timer_air():
    st=Show(plate('hall',.5,4))
    def f(fr,t): dial(st,fr,55-t*.5,1)
    st.run('timer_air',f)
@card
def buriedbox():
    st=Show(sheet((120,112,98),39)); ph=Cut(1000,680).rect(0,0,1000,680,WHITE).rect(36,36,964,600,(150,146,136)).poly([(36,420),(964,380),(964,600),(36,600)],(112,104,90)).rect(380,400,640,520,(70,58,44),4).line([(380,440),(640,440)],(50,40,30),5).text(500,640,'FBI OFFICE WALL',BE,40).done(3); m=[man(330,(44,44,48)) for _ in range(3)]; cap=label('OUR DRAWING',30); nail=Cut(20,20).ell(10,10,10,10,INK).done(0)
    def f(fr,t): st.put(fr,ph,960,540,-1.5,1+.01*t,1,1); [st.put(fr,m[i],(700,1060,1230)[i],500+(i%2)*16,0,1,1,2+i) for i in range(3)]; st.put(fr,nail,960,190); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('buriedbox',f)
@card
def twopages():
    st=Show(sheet((52,56,68),40),14)
    def crop(n,b):
        im=Image.open(I+'log_'+n+'.jpg').convert('L'); k=im.width/1000; im=im.crop([int(v*k) for v in b]); im=im.resize((1560,int(1560*im.height/im.width)),Image.LANCZOS); a=np.asarray(im).astype(np.float32)[...,None]/255; a=np.array([30,32,40])+(np.array([240,234,220])-np.array([30,32,40]))*a; return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    A=crop('memo',(356,260,920,304)); B=crop('0143',(112,318,880,424)); 
    def pg(im): c=Cut(1560,im.height+40).rect(0,0,1560,im.height+40,CREAM); c.paste(im,0,20); return c.done(6)
    A,B=pg(A),pg(B); la=label('TOLD TO WASHINGTON, THAT NIGHT',72,YEL,INK,AN); lb=label('DICTATED AT 1:33 A.M.',72,YEL,INK,AN)
    def f(fr,t): st.put(fr,A,960,300+(1-drop(t,0))*-500,-1,1,1,1); st.put(fr,la,560,118,-1.5,1,drop(t,.3),2); st.put(fr,B,960,795+(1-drop(t,.5))*700,.8,1,1,3); st.put(fr,lb,1400,535,1.2,1,drop(t,.9),4)
    st.run('twopages',f)
@card
def prison():
    st=Show(sheet((40,46,60),41)); w=Cut(1500,520).rect(0,120,1500,520,(104,104,110)).rect(0,120,1500,150,(70,70,78)).rect(80,0,260,520,(122,122,128)).rect(1240,0,1420,520,(122,122,128)); [w.rect(360+i*150,230,420+i*150,360,(24,26,34),3) for i in range(6)]; w=w.done(6); m=man(230,INK); a=label('JANUARY 11, 1957',70,YEL,INK,AN); cap=label('OUR DRAWING',30)
    def f(fr,t): st.put(fr,w,960,520,0,1,1,1); st.put(fr,m,300+120*t,880,0,1,1,2); st.put(fr,a,960,130,0,1,1,3); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('prison',f)
@card
def hesays():
    st=Show(sheet((196,60,46),14)); p=parcel(430,330); a=label('SHE SAYS: A PRESENT',92,CREAM,INK,AN); b=label('HE SAYS: NOTHING',92,INK,WHITE,AN)
    def f(fr,t): st.put(fr,p,960,300,-4,1,1,1); st.put(fr,a,960,640,-1,1,drop(t,.1),2); st.put(fr,b,960,840,1,1,drop(t,1.2),3)
    st.run('hesays',f)
def go(n): C[n](); return n
@card
def clock_late():
    st=Show(plate('field',.5,5))
    def f(fr,t): m=30+7*ease(t,.0,.3)+8*ease(t,1.1,1.35)+5*ease(t,1.55,1.8); st.put(fr,clock(330,18,m),960,500,0,1,1,1)
    st.run('clock_late',f)
@card
def claim():
    st=Show(sheet((206,190,150),21)); tk=Cut(700,330).poly([(0,150),(120,120),(250,170),(330,120),(330,250),(20,262)],RED).poly([(300,80),(390,40),(470,96),(500,190),(480,262),(310,262)],RED).poly([(470,150),(600,190),(640,230),(560,262),(470,262)],RED).poly([(338,100),(390,66),(440,110),(420,150),(345,150)],INK).ell(110,266,46,40,INK).ell(110,266,18,14,GREY).ell(560,276,44,36,INK).ell(560,276,16,12,GREY).line([(20,160),(200,200)],INK,6).line([(480,170),(600,240)],INK,6).done(6)
    p=Cut(700,520).rect(0,0,700,520,CREAM,8).rect(0,0,700,90,NAVY,8).text(350,47,'INSURANCE CLAIM',AN,56,WHITE)
    for i,w in enumerate((520,440,560,300)): p.rect(60,140+i*58,60+w,154+i*58,GREY)
    p=p.done(7); sp=label('PAID',190,RED,WHITE,AN); cap=label('OUR DRAWING',30)
    def f(fr,t): st.put(fr,tk,560,600,-5,1.25,1,1); st.put(fr,p,1370,500+(1-drop(t,.1))*700,3,1,1,2); (st.put(fr,sp,1400,640,-10,1+.5*(1-drop(t,1.3,.2)),1,3) if t>1.3 else None); st.put(fr,cap,1770,1030,0,1,.8)
    st.run('claim',f)
@card
def parcelhome():
    st,h=house('day',SKY); g=Cut(1920,200).rect(0,0,1920,200,(120,140,104)).done(0,0); pc=parcel(230,180,False); m=man(300,NAVY)
    def f(fr,t): st._p(fr,g,-40,900); st.put(fr,h,1080,640,0,1,1,1); q=ease(t,.6,4.2); st.put(fr,m,210+780*q,800+abs(math.sin(t*7))*-10*(q<1),0,1,1,2); st.put(fr,pc,310+780*q,800,-4,.62,1,3)
    st.run('parcelhome',f)
@card
def gossip():
    st=Show(sheet((206,190,150),21)); 
    def hs(c): h=Cut(480,360).poly([(-10,150),(240,10),(490,150)],(92,44,40)).rect(20,142,460,360,c).rect(210,220,270,360,(110,52,40),4)
    def hs(c): return Cut(480,360).poly([(0,150),(240,10),(480,150)],(92,44,40)).rect(24,146,456,360,c).rect(210,230,270,360,(110,52,40),4).rect(70,200,150,280,SKY,3).rect(330,200,410,280,SKY,3).done(6)
    a,b=hs((206,190,160)),hs((150,170,150)); la,lb=label("GLORIA'S MOTHER",54,NAVY,WHITE,AN),label('A NEIGHBOUR',54,NAVY,WHITE,AN); pc=parcel(150,118,False)
    def f(fr,t):
        st.put(fr,a,430,620,0,1.15,1,1); st.put(fr,b,1490,620,0,1.15,1,2); st.put(fr,la,430,910,-1,1,1,3); st.put(fr,lb,1490,910,1,1,1,4); d=ImageDraw.Draw(fr); q=ease(t,.5,2.6)
        for i in range(int(16*q)): u=i/15; x=700+520*u; y=430-220*math.sin(math.pi*u); d.ellipse((x-7,y-7,x+7,y+7),fill=INK)
        u=q; st.put(fr,pc,700+520*u,430-220*math.sin(math.pi*u),6,1,1,5)
    st.run('gossip',f)
@card
def scraps():
    st=Show(sheet((196,190,176),12)); a=Cut(560,420).poly([(30,120),(150,30),(330,70),(420,20),(530,140),(500,300),(380,390),(240,340),(110,400),(20,260)],(120,70,42)).line([(60,150),(200,70),(330,100),(430,60)],(210,170,120),5).ell(300,240,20,20,(190,160,90)).done(6)
    t_=Cut(560,420); t_.poly([(40,60),(200,20),(330,60),(520,40),(500,230),(540,360),(360,390),(220,350),(60,400),(20,220)],RED); b=t_.im; d=Image.new('RGBA',b.size,(0,0,0,0)); e=ImageDraw.Draw(d)
    for i in range(0,700,90): e.rectangle((i*S,0,(i+26)*S,b.height),fill=(28,60,44,150)); e.rectangle((0,i*S,b.width,(i+26)*S),fill=(28,60,44,150)); e.rectangle(((i+52)*S,0,(i+57)*S,b.height),fill=(250,214,90,220)); e.rectangle((0,(i+52)*S,b.width,(i+57)*S),fill=(250,214,90,220))
    d.putalpha(Image.composite(d.getchannel('A'),Image.new('L',b.size,0),b.getchannel('A'))); b.alpha_composite(d); b=t_.done(6); la,lb=label('BROWN SUITCASE',70,INK,YEL,AN),label('RED TARTAN CANVAS',70,INK,YEL,AN); cap=label('OUR DRAWING',30)
    def f(fr,t):
        st.put(fr,a,560,440,-4,1.2*(1+.2*(1-drop(t,0,.3))),1,1); st.put(fr,la,560,820,-1,1,1,2)
        if t>2.0: st.put(fr,b,1360,440,5,1.2*(1+.2*(1-drop(t,2.0,.3))),1,3); st.put(fr,lb,1360,820,1,1,1,4)
        st.put(fr,cap,1770,1030,0,1,.8)
    st.run('scraps',f)
@card
def takenback():
    st=Show(sheet((52,56,68),40)); im=Image.open(I+'log_0117.jpg').convert('L'); k=im.width/1000; im=im.crop([int(v*k) for v in (100,860,880,1112)]); im=im.resize((1560,int(1560*im.height/im.width)),Image.LANCZOS); a=np.asarray(im).astype(np.float32)[...,None]/255; a=np.array([30,32,40])+(np.array([240,234,220])-np.array([30,32,40]))*a; z=1560/780; y0,y1=int((926-860)*z),int((951-860)*z); a[y0:y1,int(8*z):int(620*z)]*=np.array([1,.86,.3]); c=Cut(1560,im.height+40).rect(0,0,1560,im.height+40,CREAM); c.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'),0,20); c=c.done(6); sp=label('TAKEN BACK',240,RED,WHITE,AN)
    def f(fr,t): st.put(fr,c,960,500,-1,1,1,1); (st.put(fr,sp,1020,640,-8,1+.6*(1-drop(t,1.15,.2)),1,2) if t>1.15 else None)
    st.run('takenback',f)
@card
def thousand():
    st=Show(sheet(NAVY,24),8); a=man(104,CREAM); P=[(60+i*64,70+j*118) for j in range(9) for i in range(29)]; c=[p for p in P]; c.sort(key=lambda p:((p[0]-960)/1.8)**2+(p[1]-540)**2)
    def f(fr,t):
        n=int(44+(len(P)-44)*ease(t,.35,1.9))
        for i,(x,y) in enumerate(c[:n]): st._p(fr,a,x-a.width//2,y-a.height//2)
    st.run('thousand',f)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); t=sys.argv[1:] or [n for n in C if not os.path.exists(O+n+'.mp4')]
    with ProcessPoolExecutor(4) as e:
        for n in e.map(go,t): print(n,end=' ',flush=True)
