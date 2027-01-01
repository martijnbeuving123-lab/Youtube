"""Our own chalk drawings on black paper, drawn stroke by stroke (this film's look). ~/kvenv/bin/python chalk.py [names] [--still]
Everything here is our drawing; nothing imitates a photograph. Used where no picture exists."""
import sys,os,math,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
V=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(V)); W,H,FPS=1920,1080,25
WH,RED,YEL,BLU,GRN,OR,GR=(236,234,226),(226,62,52),(255,214,70),(92,160,226),(96,190,120),(236,140,60),(128,126,120)
F=lambda s,k='a':ImageFont.truetype({'a':R+'/tools/fonts/Anton-Regular.ttf','b':R+'/tools/fonts/InterDisplay-Bold.otf','s':R+'/tools/fonts/Inter-SemiBold.otf'}[k],s)
rs=np.random.default_rng(7)
def _paper():
    n=rs.normal(0,1,(H//2,W//2)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.1),(W,H)); b=cv2.resize(rs.normal(0,1,(27,48)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    yy,xx=np.mgrid[0:H,0:W]; v=1-.35*((xx/W-.5)**2+(yy/H-.5)**2)*2; return np.clip(np.stack([23+6*b+5*n,25+6*b+5*n,29+6*b+5*n],-1)*v[...,None],0,255).astype(np.float32)
PAPER=_paper(); GRAIN=np.clip(.62+.75*cv2.GaussianBlur(rs.normal(0,1,(H,W)).astype(np.float32),(0,0),1.0),0.08,1.25)
def jit(p,a=1.6,step=14):
    """make a line a little unsteady"""
    p=np.asarray(p,float); out=[p[0]]
    for a0,b0 in zip(p,p[1:]):
        n=max(1,int(np.hypot(*(b0-a0))/step)); out+= [a0+(b0-a0)*k/n for k in range(1,n+1)]
    o=np.array(out); r=np.random.default_rng(len(o)*13+int(o.sum())%997); return o+cv2.GaussianBlur(r.normal(0,a*2,(len(o),2)).astype(np.float32),(1,5),0).reshape(-1,2)
L=lambda *p:[tuple(q) for q in p]
def rect(x,y,w,h): return L((x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y))
def arc(cx,cy,rx,ry=None,a=0,b=360,n=40): ry=ry or rx; return [(cx+rx*math.cos(math.radians(a+(b-a)*k/n)),cy+ry*math.sin(math.radians(a+(b-a)*k/n))) for k in range(n+1)]
def fill(x,y,w,h,g=17): return [L((x+k,y+2),(x+k-int(min(h*.35,90)),y+h-2)) for k in range(0,int(w)+int(min(h*.35,90)),g)]
class S:
    def __init__(s,dur=8): s.st=[]; s.tx=[]; s.fx=[]; s.dur=dur; s.t=0.0; s.zoom=(1.0,1.06); s.c=(.5,.5)
    def d(s,pts,c=WH,w=7,t=None,d=.5,a=1.0):
        """one stroke: starts at t (None: after the last one), takes d seconds"""
        t=s.t if t is None else t; s.st.append((jit(pts),c,w,t,d,a)); s.t=max(s.t,t+d); return s
    def many(s,ls,c=WH,w=7,t=None,d=.6,a=1.0):
        t=s.t if t is None else t
        for k,l in enumerate(ls): s.st.append((jit(l),c,w,t+d*k/len(ls),max(.08,d/len(ls)*1.5),a))
        s.t=max(s.t,t+d); return s
    def text(s,x,y,t_,size,c=WH,t=0,k='a',anchor='mm',d=.25): s.tx.append((x,y,t_,size,c,t,k,anchor,d)); return s
    def f(s,fn): s.fx.append(fn); return s
def frames(s):
    lay=[]; 
    for p,c,w,t,d,a in s.st: lay.append((p,c,w,t,d,a))
    base=np.zeros((H,W,3),np.float32); cov=np.zeros((H,W),np.float32); done=set()
    txt=[]
    for x,y,t_,size,c,t,k,anc,d in s.tx:
        im=Image.new('L',(W,H),0); ImageDraw.Draw(im).text((x,y),t_,font=F(size,k),fill=255,anchor=anc); txt.append((np.asarray(im).astype(np.float32)/255*np.clip(GRAIN+.25,0,1),c,t,d))
    prog=[0]*len(lay); n=int(s.dur*FPS); M=np.zeros((H,W),np.uint8)
    last=None
    for i in range(n):
        t=i/FPS; dirty=last is None or bool(s.fx) or any(t0<=t<=t0+d+.08 for _,_,t0,d in txt)
        for k,(p,c,w,t0,d,a) in enumerate(lay):
            e=min(1,max(0,(t-t0)/max(d,.04))); m=int(round(e*(len(p)-1)))
            if m>prog[k]:
                dirty=True
                M[:]=0; cv2.polylines(M,[np.round(p[prog[k]:m+1]*8).astype(np.int32)],False,255,w,cv2.LINE_AA,3); x0,y0=np.maximum(p[prog[k]:m+1].min(0)-w-2,0).astype(int); x1,y1=(p[prog[k]:m+1].max(0)+w+3).astype(int); x0,y0=min(x0,W-1),min(y0,H-1); x1,y1=max(x1,x0+1),max(y1,y0+1)
                sl=(slice(y0,y1),slice(x0,x1)); al=M[sl].astype(np.float32)/255*np.clip(GRAIN[sl],0,1)*a; base[sl]=base[sl]*(1-al[...,None])+np.array(c,np.float32)*al[...,None]; cov[sl]=np.maximum(cov[sl],al); prog[k]=m
        if dirty:
            f=PAPER*(1-cov[...,None])+base*1.0
            for al,c,t0,d in txt:
                e=min(1,max(0,(t-t0)/d))
                if e>0: f=f*(1-(al*e)[...,None])+np.array(c,np.float32)*(al*e)[...,None]
            for fn in s.fx: f=fn(f,t)
            last=np.clip(f,0,255).astype(np.uint8)
        f=last
        z=s.zoom[0]+(s.zoom[1]-s.zoom[0])*min(1,t/s.dur)
        if abs(z-1)>1e-3: ww,hh=W/z,H/z; x=(W-ww)*s.c[0]; y=(H-hh)*s.c[1]; f=cv2.warpAffine(f,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        yield np.clip(f,0,255).astype(np.uint8)
def write(name,s,still=False):
    o=f'{V}/assets/cards/{name}.mp4'
    if still:
        fr=list(frames(s)); k=[int(len(fr)*q) for q in (.15,.45,.95)]; Image.fromarray(np.hstack([cv2.resize(fr[j],(640,360),interpolation=cv2.INTER_AREA) for j in k])).save(f'{V}/assets/cards/{name}.still.jpg'); return
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for f in frames(s): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
# ---- light
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def glow(x,y,r,c,a): return np.array(c,np.float32)*(a*np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r)))[...,None]
def lamp(path,r,c=(255,236,190),a=.5):
    def fn(f,t):
        g=path(t)
        return f if g is None else np.minimum(255,f+glow(g[0],g[1],g[2] if len(g)>2 else r,c,a))
    return fn
def dark(r0=430,amb=.16,path=lambda t:(960,540),t0=0):
    """only what the torch touches can be seen"""
    def fn(f,t):
        x,y=path(t)[:2]; d=np.hypot(xx-x,(yy-y)*1.1); m=amb+(1-amb)*np.clip((r0-d)/130+.5,0,1); return f*m[...,None]+np.array((26,24,14),np.float32)*np.clip(1-d/r0,0,1)[...,None]
    return fn
ez=lambda x:(lambda y:y*y*(3-2*y))(min(1,max(0,x)))
# ---- things
def car(s,x,y,k=1.0,c=WH,wood=None,t=0,d=1.0,face=1):
    q=lambda pts:[(x+face*p[0]*k,y+p[1]*k) for p in pts]
    s.d(q([(-420,0),(-430,-70),(-400,-110),(-250,-125),(-160,-225),(150,-225),(270,-125),(400,-105),(430,-60),(425,0)]),c,8,t,d*.5); s.d(q([(425,0),(330,0)]),c,8,t+d*.5,d*.05); s.d(q([(190,0),(-190,0)]),c,8,t+d*.5,d*.1); s.d(q([(-330,0),(-420,0)]),c,8,t+d*.55,d*.05)
    for cx in (-260,260): s.d(q(arc(cx,8,68)),c,8,t+d*.55,d*.2); s.d(q(arc(cx,8,30)),GR,5,t+d*.7,d*.1)
    s.d(q([(-205,-128),(-140,-205),(-10,-205),(-10,-128),(-205,-128)]),BLU,5,t+d*.7,d*.15); s.d(q([(20,-128),(20,-205),(135,-205),(225,-128),(20,-128)]),BLU,5,t+d*.75,d*.15); s.d(q([(5,-120),(5,-10)]),c,5,t+d*.9,d*.05); s.d(q([(30,-95),(75,-95)]),c,7,t+d*.92,d*.05)
    if wood: s.many([q([(-395,-84+j),(395,-80+j)]) for j in range(0,56,13)],wood,6,t+d*.9,d*.35)
    return s
def door(s,x,y,w=300,h=640,c=WH,t=0,d=.8):
    s.d(rect(x,y,w,h),c,9,t,d*.5); 
    for j in (0,1): s.d(rect(x+45,y+50+j*(h*.47),w-90,h*.37),c,5,t+d*.5,d*.2)
    s.d(arc(x+w-32,y+h*.52,11),YEL,8,t+d*.8,d*.2); return s
def chair(s,x,y,k=1.0,c=WH,t=0,d=.3,w=7):
    q=lambda p:[(x+a*k,y+b*k) for a,b in p]
    s.d(q([(-45,-120),(45,-120),(45,0),(-45,0),(-45,-120)]),c,w,t,d*.5); s.d(q([(-45,0),(-58,38),(58,38),(45,0)]),c,w,t+d*.5,d*.2); s.many([q([(-55,38),(-55,110)]),q([(55,38),(55,110)])],c,w,t+d*.7,d*.3); return s
def face(s,x,y,k=1.0,c=WH,t=0,d=.5): s.d([(x+a*k,y+b*k) for a,b in arc(0,0,46,58)],c,7,t,d*.6); s.d([(x+a*k,y+b*k) for a,b in [(-100,150),(-78,86),(-20,62),(20,62),(78,86),(100,150)]],c,7,t+d*.6,d*.4); return s
def clockface(s,x,y,r,t=0,c=WH): 
    s.d(arc(x,y,r),c,10,t,.5); s.many([L((x+r*.86*math.sin(a),y-r*.86*math.cos(a)),(x+r*.95*math.sin(a),y-r*.95*math.cos(a))) for a in [k*math.pi/6 for k in range(12)]],c,7,t+.3,.4); return s
def hand(x,y,r,a0,a1,t0,t1,c=RED,w=12):
    def fn(f,t):
        a=math.radians(a0+(a1-a0)*ez((t-t0)/(t1-t0))); f=f.copy(); cv2.line(f,(int(x),int(y)),(int(x+r*math.sin(a)),int(y-r*math.cos(a))),c,w,cv2.LINE_AA)
        if a1!=a0:
            m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(int(x),int(y)),(int(r*.8),)*2,-90,a0,math.degrees(a),255,-1); f=f*(1-.28*(m[...,None]/255.*np.clip(GRAIN,0,1)[...,None]))+np.array(c,np.float32)*.28*(m[...,None]/255.*np.clip(GRAIN,0,1)[...,None])
        return f
    return fn
def road(s,t=0,d=.8,hor=420,c=WH):
    s.d(L((0,hor),(W,hor)),GR,5,t,d*.3); s.d(L((880,hor),(120,H)),c,8,t+d*.2,d*.4); s.d(L((1040,hor),(1800,H)),c,8,t+d*.2,d*.4)
    s.many([L((960,hor+20+j*j*13),(960,hor+32+j*j*19)) for j in range(1,7)],YEL,9,t+d*.6,d*.4); return s
SC={}
def sc(fn): SC[fn.__name__]=fn; return fn
@sc
def road1():
    s=S(9); road(s,0,.7); s.many([L((240+i*26,900+(i%3)*5),(262+i*26,868-(i%4)*6)) for i in range(18)],GRN,5,.5,.4)      # grass
    s.d(L((210,842),(262,822),(330,838),(420,846),(520,850),(600,866)),WH,13,.6,.5); s.d(arc(186,842,24),WH,11,.9,.2)                      # somebody lies there
    return s.f(lamp(lambda t:(1010+60*ez(t/5),690-250*ez(t/4.5),max(5,40-33*ez(t/4.5))),20,(255,40,30),1.0)).f(lamp(lambda t:(1120-20*ez(t/5),690-250*ez(t/4.5),max(5,40-33*ez(t/4.5))),20,(255,40,30),1.0))
@sc
def halfhour():
    s=S(9); clockface(s,960,540,390); return s.f(hand(960,540,300,0,120,.1,2.6))
@sc
def passby():
    s=S(8); road(s,0,.5); p=lambda o:(lambda t:(960+o*(8+150*ez(t/2.4)**2)+260*ez(t/2.6)**3,432+430*ez(t/2.5)**2,10+90*ez(t/2.5)**2) if t<2.7 else None)
    face(s,420,640,1.5,WH,.1,.5); return s.f(lamp(p(-1),30,(255,244,214),1.1)).f(lamp(p(1),30,(255,244,214),1.1))
@sc
def note():
    s=S(12); s.d(rect(560,110,800,860),WH,8,0,.5); s.many([L((620,300+k*200),(1300,300+k*200)) for k in range(3)],GR,4,.3,.3)
    for k,(a,c) in enumerate((('HIS FACE',WH),('HIS CAR',WH),('THE PLACE',YEL))): s.text(960,240+k*200,a,118,c,.7+k*1.15)
    return s
@sc
def lot():
    s=S(9); s.d(L((0,800),(W,790)),GR,6,0,.3); s.many([L((60+i*95+(i*37)%40,800),(80+i*95+(i*37)%40,770-(i*53)%35)) for i in range(20)],GRN,5,.1,.4); car(s,1020,790,1.15,WH,None,.3,1.1); s.d(L((150,250),(W-150,235)),GR,7,.2,.4); s.many([L((200+i*190,248),(200+i*190,300)) for i in range(9)],GR,6,.4,.3)
    return s.f(lamp(lambda t:(1420,170),60,(230,230,255),.25))
@sc
def torch():
    s=S(9); car(s,1000,850,2.1,WH,None,0,.9); pa=lambda t:(380+760*ez(t/2.6),420+150*ez(t/2.6)); s.zoom=(1,1.16); s.c=(.55,.5); return s.f(dark(300,.13,pa))
@sc
def backseat():
    s=S(9); s.d(L((140,930),(160,560),(330,500),(1580,500),(1760,560),(1790,930)),BLU,10,0,.5); s.d(L((150,760),(1780,760)),BLU,8,.3,.3); s.many([L((420+k*270,515),(430+k*270,750)) for k in range(5)],BLU,5,.3,.3)
    s.d(L((420,716),(600,690),(820,700),(1040,676),(1260,712),(1450,728)),WH,16,.5,.4); s.d(L((1040,676),(1120,640),(1260,712)),WH,13,.8,.2); s.d(arc(380,700,44),WH,13,.8,.2); s.zoom=(1.04,1.14)
    return s.f(dark(520,.12,lambda t:(820+110*math.sin(t*.9),660)))
@sc
def handcuffs():
    s=S(8); s.d(arc(690,560,190),WH,26,0,.5); s.d(arc(1230,560,190),WH,26,.3,.5); s.many([arc(875+k*48,560,28,20) for k in range(4)],GR,12,.7,.3); s.many([L((690+190*math.cos(a),560+190*math.sin(a)),(690+160*math.cos(a),560+160*math.sin(a))) for a in np.linspace(2,4,9)],WH,7,.8,.2); return s
def jury(no,yes,t0=.9,each=.28):
    s=S(12); P=[(330+(k%6)*252,360+(k//6)*340) for k in range(12)]
    for k,(x,y) in enumerate(P): chair(s,x,y,1.0,GR,.05*k,.3)
    for k in range(12): c=YEL if k>=12-yes else RED; chair(s,*P[k],1.0,c,t0+k*each,.2,10)
    return s,P
@sc
def ninethree(): s,P=jury(9,3); s.text(960,985,'9  :  3',130,WH,4.6); return s
@sc
def chairs(): s,P=jury(12,0,99); return s
@sc
def guilty():
    s=S(11); 
    for k,n in enumerate(('CAROL ALFORD','AUDREY NELSON','GUADALUPE APODACA')):
        t=1.3+k*1.75; s.text(250,270+k*260,n,112,WH,.1,'a','lm'); s.d(L((1500,262+k*260),(1560,330+k*260),(1690,170+k*260)),YEL,24,t,.3)
    return s
@sc
def thirty(): s=S(9); clockface(s,620,540,360); s.text(1390,470,'30',420,RED,.9); s.text(1390,770,'MINUTES',120,WH,1.1); return s.f(hand(620,540,275,0,180,.2,2.2))
@sc
def twohours(): s=S(8); clockface(s,620,540,360); s.text(1390,470,'2',420,YEL,.5); s.text(1390,770,'HOURS',120,WH,.6); return s.f(hand(620,540,275,0,719,.2,2.4,YEL))
@sc
def house():
    s=S(9); s.d(L((520,470),(960,210),(1400,470)),WH,11,0,.35); s.d(L((580,440),(580,900),(1340,900),(1340,440)),WH,10,.2,.4); s.d(rect(860,600,190,300),YEL,9,.5,.3); s.many([rect(660,560,130,130),rect(1130,560,130,130)],WH,7,.6,.3); s.many(fill(868,608,172,284,15),YEL,8,2.6,.5); s.d(L((0,905),(W,905)),GR,6,0,.3)
    s.many([L((760-i*95,930+(i%2)*26),(726-i*95,936+(i%2)*26)) for i in range(8)][::-1],RED,13,.9,1.5); return s
@sc
def asleep():
    s=S(9); s.d(L((0,830),(W,830)),GR,6,0,.3); car(s,960,820,1.6,WH,None,.1,1.0); s.zoom=(1,1.2); s.c=(.4,.55); s.d(arc(842,560,34,28),YEL,10,1.3,.3); s.d(L((880,586),(960,598)),YEL,10,1.5,.2); return s
@sc
def screams():
    s=S(10); s.d(rect(330,300,480,420),WH,10,0,.4); s.d(rect(1120,300,480,420),WH,10,.2,.4); face(s,570,520,1.25,RED,.5,.4); s.d(arc(570,552,15,22),RED,8,.9,.2); face(s,1360,520,1.25,YEL,3.1,.4); s.d(arc(1360,552,15,22),YEL,8,3.5,.2)
    for x,c,t in ((570,RED,1.2),(1360,YEL,3.8)): s.many([L((x+math.cos(a)*120,500+math.sin(a)*120),(x+math.cos(a)*205,500+math.sin(a)*205)) for a in np.linspace(-2.9,-.24,9)],c,9,t,.4)
    s.d(L((0,960),(W,960)),GR,6,.2,.3); return s
@sc
def wagon(): s=S(9); s.d(L((0,850),(W,850)),GR,6,0,.3); car(s,960,840,1.7,WH,OR,.1,1.3); return s.f(lamp(lambda t:(1720,690),70,(255,240,200),.55))
@sc
def cardoor():
    s=S(9); s.d(L((420,150),(1500,150),(1560,930),(420,930),(420,150)),WH,12,0,.4); s.d(L((500,230),(1410,230),(1440,520),(500,520),(500,230)),BLU,8,.3,.3); s.d(L((1180,620),(1380,620)),YEL,22,.5,.3)
    def pull(f,t):
        for a in (1.6,3.7):
            if a<t<a+.45: k=math.sin((t-a)/.45*math.pi); return cv2.warpAffine(f.astype(np.float32),np.float32([[1,0,90*k],[.03*k,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        return f
    return s.f(pull)
@sc
def traffic():
    s=S(8); s.many([L((0,y),(W,y)) for y in (250,830)],WH,9,0,.3); s.many([L((40+i*200,540),(150+i*200,540)) for i in range(10)],YEL,10,.1,.4); s.many([L((960+(i%2)*26-13,960-i*88),(972+(i%2)*26-13,925-i*88)) for i in range(10)],RED,15,.6,2.6)
    for o,y,d in ((0,400,1),(.9,690,-1),(1.7,400,1),(2.3,690,-1)):
        for dy in (-34,34): s.f(lamp((lambda o,y,d,dy:lambda t:((-200 if d>0 else W+200)+d*((t-o)*1900),y+dy) if 0<t-o<1.4 else None)(o,y,d,dy),46,(255,246,214),1.1))
    return s
@sc
def stand():
    s=S(10); s.d(L((560,930),(560,560),(1360,560),(1360,930)),WH,11,0,.4); s.d(L((520,560),(1400,560)),WH,16,.3,.2); s.many([rect(620,620,300,250),rect(1000,620,300,250)],GR,6,.4,.3); chair(s,960,420,1.35,WH,.5,.4); s.d(L((1230,555),(1200,430),(1130,392)),YEL,9,.9,.2); s.d(arc(1112,386,22,16),YEL,11,1.0,.2); return s.f(lamp(lambda t:(960,330),260,(255,240,200),.13))
@sc
def walking():
    s=S(8); road(s,0,.5,380); face(s,700,560,1.4,WH,.3,.4); s.d(L((700,650),(694,800),(650,960)),WH,11,.6,.2); s.d(L((694,800),(742,955)),WH,11,.7,.2)
    return s.f(lamp(lambda t:(1010,402+190*ez((t-.8)/3.2),8+48*ez((t-.8)/3.2)) if t>.8 else None,30,(255,244,214),1.0)).f(lamp(lambda t:(1040+110*ez((t-.8)/3.2),402+190*ez((t-.8)/3.2),8+48*ez((t-.8)/3.2)) if t>.8 else None,30,(255,244,214),1.0))
@sc
def knock():
    s=S(9); door(s,760,130,420,830,WH,0,.6)
    for k,t in enumerate((1.0,1.25,1.5,1.75)): s.many([L((960+math.cos(a)*(70+k*16),430+math.sin(a)*(70+k*16)),(960+math.cos(a)*(128+k*22),430+math.sin(a)*(128+k*22))) for a in np.linspace(0,6.28,10)[:-1]+k*.2],RED,10,t,.12)
    def sh(f,t):
        for a in (1.0,1.25,1.5,1.75):
            if a<t<a+.1: return np.roll(f,9 if int(a*4)%2 else -9,1)
        return f
    return s.f(sh)
@sc
def nails():
    s=S(11); s.d(rect(520,210,880,640),WH,9,0,.5); s.d(L((520,330),(1400,330)),WH,6,.4,.2); s.text(960,270,'EVIDENCE',74,WH,.5); s.text(590,425,'CAROL ALFORD',76,YEL,.8,'a','lm'); s.text(590,520,'13 JULY 1987',56,WH,1.0,'a','lm'); s.many([arc(660+k*150,700,42,62,200,340) for k in range(5)],WH,11,1.2,.5)
    def yr(f,t):
        y=int(1987+25*ez((t-3.0)/4.2)); im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)); ImageDraw.Draw(im).text((960,950),str(y),font=F(120),fill=RED if y<2012 else YEL,anchor='mm'); return np.asarray(im).astype(np.float32)
    return s.f(yr)
@sc
def dna():
    s=S(10); r=np.random.default_rng(3); ys=sorted(r.integers(200,860,13)); w=r.integers(7,26,13)
    for c,(x,n,t) in enumerate(((560,'AUDREY NELSON',0),(1360,'GUADALUPE APODACA',1.6))): s.text(x,110,n,66,WH,t); s.d(rect(x-190,165,380,760),GR,6,t,.4); s.many([L((x-150,int(y)),(x+150,int(y))) for y in ys],YEL if c else BLU,15,t+.4,1.0)
    s.many([L((770,int(y)),(1150,int(y))) for y in ys[::3]],RED,7,3.4,.7); return s
@sc
def phone():
    s=S(9); s.d(rect(700,160,520,780),WH,10,0,.4); s.d(L((700,250),(1220,250)),WH,6,.3,.2); s.text(960,210,'ODESSA, TEXAS',52,YEL,.6); s.many([arc(810+(k%3)*150,370+(k//3)*140,44) for k in range(12)],WH,8,.4,.8); return s
@sc
def letter():
    s=S(11); s.d(rect(500,90,920,900),WH,9,0,.5); s.text(960,190,'DISTRICT ATTORNEY',70,WH,.6); s.text(960,262,'ECTOR COUNTY, TEXAS',46,GR,.8); s.many([L((590,370+k*78),(590+[720,690,740,520][k],366+k*78)) for k in range(4)],GR,7,1.1,1.6); s.text(960,720,'NO DEATH PENALTY',98,YEL,3.0); s.d([(980+k*7,880+22*math.sin(k*.55)-k*.4) for k in range(48)],BLU,9,4.0,.8); return s
@sc
def table():
    s=S(10); s.d(L((420,650),(1500,650)),WH,15,0,.3); s.many([L((520,655),(520,930)),L((1400,655),(1400,930))],WH,10,.2,.2); chair(s,300,700,1.7,WH,.3,.4); chair(s,1620,700,1.7,WH,.4,.4); s.d(L((960,0),(960,170)),GR,7,.4,.2); s.d(L((860,240),(900,170),(1020,170),(1060,240),(860,240)),YEL,9,.5,.3); return s.f(lamp(lambda t:(960,400),230,(255,236,180),.18))
@sc
def killer():
    s=S(6); s.text(960,330,'RAPIST',230,GR,.0); s.d(L((610,350),(1310,312)),RED,26,1.0,.3); s.text(960,720,'KILLER',380,RED,1.6,d=.06); return s
@sc
def denture():
    s=S(9); s.d(arc(960,330,330,330,20,160),WH,13,0,.4); s.d(arc(960,330,210,190,20,160),RED,10,.3,.3); s.many([arc(960+270*math.cos(a),330+265*math.sin(a),38,46) for a in np.linspace(.42,2.72,9)],WH,10,.5,.8); s.text(960,860,'SHE WORE A DENTURE',104,YEL,1.9); return s
@sc
def tally65():
    s=S(9); g=[]
    for k in range(65): a,b=divmod(k,5); x=250+(a%7)*212+b*32; y=240+(a//7)*300; g.append(L((x,y),(x+4,y+200)) if b<4 else L((x-146,y+180),(x+14,y+24)))
    return s.many(g,WH,11,.2,5.2).text(1550,870,'65',300,YEL,5.2)
@sc
def certificate():
    s=S(13); s.d(rect(430,70,1060,940),WH,9,0,.4); s.text(960,165,'CERTIFICATE OF DEATH',80,WH,.4); s.text(520,300,'CAUSE',50,GR,.6,'a','lm')
    for k,(a,t) in enumerate((('OVERDOSE',5.0),('ACCIDENT',6.3),('UNDETERMINED',7.6))): s.text(960,420+k*190,a,140,WH,t-3.2)
    return s.d(L((560,940),(1360,940)),GR,5,.7,.3)
@sc
def frame():
    s=S(10); s.d(rect(620,110,680,860),WH,14,0,.6); s.d(rect(670,160,580,760),GR,6,.4,.4); s.d(arc(960,110,10),RED,20,.7,.1); s.text(960,545,'?',380,RED,1.2); return s
@sc
def sleeper():
    s=S(8); s.d(rect(300,480,1320,420),WH,10,0,.4); s.many([L((300,620),(1620,620)),L((300,760),(1620,760))],GR,5,.3,.2); s.d(L((960,150),(960,410)),WH,8,.3,.2); s.text(960,300,'SHELTER',150,YEL,.5); return s
import json
def us(s,t=0,d=.8):
    M=json.load(open(V+'/us.json')); k=1620/M['w']; ox,oy=150,1000; q=lambda p:(ox+p[0]*k,oy-p[1]*k)
    s.many([[q(p) for p in c[::max(1,len(c)//160)]] for c in M['coast']],WH,6,t,d); s.many([[q(p) for p in c] for c in M['countries']],WH,5,t,d); s.many([[q(p) for p in c[::2]+c[-1:]] for c in M['states']],GR,3,t+.1,d,.55); return {a:q(b) for a,b in M['P'].items()},[q(b) for b in M['D']]
def pin(s,p,name,t,c=RED,dx=26,an='lm',size=52): s.d(arc(p[0],p[1],11),c,13,t,.15); s.text(p[0]+dx,p[1],name,size,WH,t+.1,'a',an)
def trip(s,a,b,c,t,d=1.2,h=70): s.d([(a[0]+(b[0]-a[0])*k/30,a[1]+(b[1]-a[1])*k/30-h*math.sin(math.pi*k/30)) for k in range(31)],c,9,t,d)
@sc
def map_west(): s=S(9); P,_=us(s); pin(s,P['gainesville'],'GAINESVILLE',.5,GR,-26,'rm'); trip(s,P['gainesville'],P['sd'],RED,.9,1.8); pin(s,P['sd'],'SAN DIEGO',2.7,RED); return s
@sc
def map_south(): s=S(9); P,_=us(s); pin(s,P['stlouis'],'ST LOUIS',.9,RED); s.zoom=(1.05,1.6); s.c=(.66,.5); return s
@sc
def map_money(): s=S(9); P,_=us(s); pin(s,P['louisville'],'LOUISVILLE',2.6,YEL); s.many([L((P['la'][0]+(P['louisville'][0]-P['la'][0])*k/16,P['la'][1]+(P['louisville'][1]-P['la'][1])*k/16-60*math.sin(math.pi*k/16)),(P['la'][0]+(P['louisville'][0]-P['la'][0])*(k+.55)/16,P['la'][1]+(P['louisville'][1]-P['la'][1])*(k+.55)/16-60*math.sin(math.pi*(k+.55)/16))) for k in range(16)],YEL,10,.7,1.8); return s
@sc
def map_texas(): s=S(8); P,_=us(s); pin(s,P['la'],'CALIFORNIA',.4,GR); trip(s,P['la'],P['decatur'],YEL,.8,1.5); pin(s,P['decatur'],'TEXAS',2.3,YEL); return s
@sc
def map_fla(): s=S(9); P,_=us(s); pin(s,P['gainesville'],'JANUARY 1984',.8,RED,-26,'rm',60); s.zoom=(1.05,1.55); s.c=(.85,.92); return s
@sc
def map_93():
    s=S(13); P,D=us(s); r=np.random.default_rng(2)
    for k in range(len(D)): s.d(arc(D[k][0],D[k][1],9),RED,11,1.0+k*.12,.1)
    s.text(330,800,'93',300,YEL,5.0); s.text(330,965,'CONFESSED',62,WH,5.3); return s
@sc
def four():
    s=S(11); s.d(L((180,800),(1740,800)),GR,6,0,.3)
    for k in range(4): chair(s,360+k*400,560,1.75,GR,.05*k,.3)
    for k in range(4): chair(s,360+k*400,560,1.75,YEL,.9+k*.75,.35,12)
    for k in range(4): s.f(lamp((lambda k:lambda t:(360+k*400,520,170) if t>1.1+k*.75 else None)(k),170,(255,225,150),.16))
    return s
@sc
def names():
    s=S(16); N=['CAROL ALFORD','AUDREY NELSON','GUADALUPE APODACA','DENISE BROTHERS','MELINDA LaPREE','PATRICIA MOUNT','CLARA BIRDLONG','ZENA JONES']
    for k,n in enumerate(N): s.text(960 if 0 else (500 if k<4 else 1420),230+(k%4)*205,n,104,WH,.05+k*1.27,d=.35)
    return s
@sc
def silent():
    s=S(9); s.d([(960+a,420+b) for a,b in [(-250,40),(-270,-30),(-190,-80),(190,-80),(270,-30),(250,40),(160,40),(140,-10),(-140,-10),(-160,40),(-250,40)]],WH,10,.1,.7)
    s.d([(960+a,420+b) for a,b in [(-130,10),(-250,230),(250,230),(130,10)]],WH,10,.7,.4); s.d(arc(960,545,78),WH,8,1.0,.3); s.many([arc(960+52*math.cos(k*.63),545+52*math.sin(k*.63),11,n=10) for k in range(10)],GR,5,1.2,.4)
    s.text(960,790,"I DIDN'T HEAR FROM ANYONE",112,WH,1.9); s.text(960,930,'FOR A LONG TIME.',112,YEL,3.4); return s
@sc
def repair():
    s=S(9); G=850; s.d(L((0,G),(W,G)),GR,7,0,.3); s.d(L((560,G),(560,250),(1720,250),(1720,G)),WH,9,.1,.6); s.text(1140,325,'REPAIRS',92,WH,.6); s.d(rect(650,430,520,280),WH,9,.5,.4); s.d(L((910,430),(910,710)),WH,6,.9,.1); s.d(rect(1280,430,330,420),WH,8,.7,.3); s.many([L((1280,430+j*60),(1610,430+j*60)) for j in range(1,7)],GR,5,.9,.3)
    def ball(f,t):
        u=max(0,t-.5); q=u%1.3/1.3; x=470-300*abs(1-2*q) if u<3.9 else 470-300+190*ez((u-3.9)/2); h=abs(math.sin(math.pi*2*q))*170 if u<3.9 else 0
        f=f.copy(); cv2.circle(f,(int(x),int(G-38-h)),34,RED,-1,cv2.LINE_AA)
        if t>4.6: a=ez((t-4.6)/1.2); g=glow(910,570,150,(255,214,70),.5*a); m=np.zeros((H,W,1),np.float32); m[435:706,655:1166]=1; f=f+g*m
        return f
    return s.f(ball)
@sc
def cradle():
    s=S(9); s.d([(560,430),(640,720),(1280,720),(1360,430)],WH,11,.1,.5); s.d([(560,430),(560,330),(660,250),(740,330),(740,430)],WH,9,.4,.3); s.d(L((560,430),(1360,430)),WH,9,.5,.3); s.d(arc(960,420,470,430,40,140),WH,11,.8,.4); s.many([L((690+k*135,450),(715+k*122,705)) for k in range(5)],GR,5,1.0,.3)
    s.d([(760,430),(840,380),(1010,372),(1180,392),(1320,430)],YEL,9,1.3,.5); return s.f(lamp(lambda t:(960,420),250,(255,225,160),.14))
@sc
def twosaw():
    s=S(9); [face(s,x,430,2.3,YEL,.1+.5*k,.5) for k,x in enumerate((640,1280))]; s.text(960,930,'TWO PEOPLE SAW HER GO',92,WH,1.2); return s
@sc
def hay():
    s=S(9); s.d(L((0,560),(W,540)),WH,7,0,.3); r=np.random.default_rng(4)
    for k,(x,y,q) in enumerate(((380,640,80),(820,600,48),(1180,590,40),(1520,690,120))): s.d(arc(x,y,q),YEL,9,.3+k*.2,.25); s.d([(x+q*.8*(1-j/40)*math.cos(j*.5),y+q*.8*(1-j/40)*math.sin(j*.5)) for j in range(40)],YEL,5,.5+k*.2,.3)
    s.many([L((int(x),int(y)),(int(x)+r.integers(-10,10),int(y)-r.integers(18,46))) for x,y in zip(r.integers(0,W,120),r.integers(780,1060,120))],GR,5,.9,.8); return s
@sc
def nostand():
    s=S(10); s.d(L((480,540),(1440,540)),GR,10,0,.3); s.many([L((520,545),(520,920)),L((1400,545),(1400,920))],GR,8,.2,.2); s.many([rect(570,600,340,270),rect(1010,600,340,270)],GR,4,.4,.3); chair(s,960,400,1.15,GR,.6,.5); return s.f(dark(330,.35,lambda t:(960,330)))
@sc
def files():
    s=S(12); s.text(500,150,'HIS LIFE',110,YEL,0); s.text(1420,150,'WOMEN FOUND DEAD',78,WH,1.6)
    for k,n in enumerate(('ARRESTS','TOWNS','DATES')): y=330+k*220; s.d(rect(250,y-75,500,150),YEL,8,.2+k*.35,.3); s.text(500,y,n,84,YEL,.35+k*.35)
    for k in range(3): y=330+k*220; s.d([(1170,y+75),(1170,y-75),(1300,y-75),(1325,y-48),(1670,y-48),(1670,y+75),(1170,y+75)],WH,8,1.7+k*.3,.3); s.many([L((1210,y+d),(1210+w_,y+d)) for d,w_ in ((-10,380),(25,300))],GR,5,1.9+k*.3,.2)
    s.many([L((760,330+a*220),(1160,330+b*220)) for a,b in ((0,1),(1,0),(1,2),(2,1))],RED,8,3.4,1.2); return s
@sc
def hall():
    s=S(10); door(s,330,210,380,720,WH,0,.5); door(s,1210,210,380,720,YEL,.3,.5); s.text(520,130,'THE RANGER',76,WH,.5); s.text(1400,130,'THE ANALYSTS',76,YEL,.8); s.many([arc(720,560,70+k*75,70+k*75,-38,38) for k in range(5)],RED,9,1.1,1.2); return s
@sc
def pleas():
    s=S(9); P,_=us(s); pin(s,P['decatur'],'TEXAS',.7,YEL,-26,'rm',70); pin(s,P['lorain'],'OHIO',1.2,YEL,26,'lm',70); s.text(960,965,'5 GUILTY PLEAS',96,WH,1.7); return s
def job(x,st): write(x,SC[x](),st); return x
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    a=[x for x in sys.argv[1:] if x[0]!='-'] or list(SC); st='--still' in sys.argv
    with ProcessPoolExecutor(int(os.environ.get('J',4))) as ex:
        for r in ex.map(job,a,[st]*len(a)): print(r,end=' ',flush=True)
