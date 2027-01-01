"""What the women and the officers saw: our own pictures made of light, dark and grain. No people are drawn. ~/kvenv/bin/python night.py [names] [--still]"""
import sys,os,math,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw
import chalk; from chalk import W,H,FPS,V,F,ez,WH,RED,YEL,GR,BLU
w,h=W//2,H//2; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); rg=np.random.default_rng(5)
NO=[cv2.resize(rg.normal(0,1,(h//2,w//2)).astype(np.float32),(w,h)) for _ in range(8)]
def g(x,y,r,a,c,sx=1.,sy=1.): return np.array(c,np.float32)*(a*np.exp(-(((xx-x)/sx)**2+((yy-y)/sy)**2)/(2*r*r)))[...,None]
def lights(f,x,y,sep,r,c,a=1.,flare=.35):
    for s in (-1,1):
        f=f+g(x+s*sep,y,r,a*255,c)+g(x+s*sep,y,r*3.2,a*70,c)+g(x+s*sep,y,r*2.2,a*flare*60,c,5,.35)
    return f
def poly(pts,soft=0):
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array(pts,float)).astype(np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255 if soft else m.astype(np.float32)/255
def mix(f,m,c): return f*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
def sky(hor,top=(9,12,24),bot=(34,36,48)): t=np.clip(yy/hor,0,1)[...,None]; return (np.array(top,np.float32)*(1-t)+np.array(bot,np.float32)*t)*(yy<hor)[...,None]
def ground(hor,a=(26,25,27),b=(11,11,13)): t=np.clip((yy-hor)/(h-hor),0,1)[...,None]; return (np.array(a,np.float32)*(1-t)+np.array(b,np.float32)*t)*(yy>=hor)[...,None]
TEX=cv2.GaussianBlur(rg.normal(0,1,(h,w)).astype(np.float32),(0,0),1.0)*4
GRASS=[]
for k in range(150):
    x=rg.uniform(-30,w+30); hh=rg.uniform(70,300); b=rg.uniform(-70,70); ww=rg.uniform(3,10); GRASS.append([(x-ww,h+10),(x+b*.45-ww*.5,h-hh*.6),(x+b,h-hh),(x+b*.45+ww*.5,h-hh*.6),(x+ww,h+10)])
GM=np.zeros((h,w),np.float32)
for p in GRASS: GM=np.maximum(GM,poly(p))
GM=cv2.GaussianBlur(GM,(0,0),3.2)
def road(f,hor,cx=480,near=620):
    m=poly([(cx-10,hor),(cx+10,hor),(cx+near,h),(cx-near,h)],1.2); f=mix(f,m*.85,(40,40,44)); return f
def dashes(f,hor,cx,t,sp=0,a=.5):
    for k in range(9):
        z=(k+((t*sp)%1))/9; z=z**2.4; y=hor+(h-hor)*z; y2=hor+(h-hor)*min(1.2,z*1.28+.004); ww=1+12*z; f=mix(f,poly([(cx-ww*.6,y),(cx+ww*.6,y),(cx+ww,y2),(cx-ww,y2)],.6)*a,(214,180,70))
    return f
N={}
def nn(d):
    def r(fn): N[fn.__name__]=(fn,d); return fn
    return r
def shake(f,t,a=2.5,z=1.05): return cv2.warpAffine(f,np.float32([[z,0,-w*(z-1)/2+a*math.sin(t*1.7)+a*.4*math.sin(t*5.1)],[0,z,-h*(z-1)/2+a*math.sin(t*1.25+1)]]),(w,h),borderMode=cv2.BORDER_REFLECT)
@nn(9)
def road1(t):
    """lying on the ground: the tail lights go away"""
    hor=250; f=sky(hor)+ground(hor)+TEX[...,None]; f=road(f,hor,560,760); k=ez(t/5.5)
    x=640-78*k; y=318-64*k; f=lights(f,x,y,46*(1-k)+2.2,15*(1-k)+1.5,(1.,.12,.08),1.1); f=f+g(x,y+60*(1-k),90*(1-k)+12,26*(1-k*.6),(1,.2,.1),2.4,.5); f=mix(f,GM,(5,8,7)); return shake(f,t,3)
@nn(9)
def grass(t):
    """the same place, nothing moves"""
    hor=250; f=sky(hor,(10,14,30),(46,46,60))+ground(hor)+TEX[...,None]; f=road(f,hor,560,760); f=f+g(800,235,70,30,(1,.8,.5),3,.4); f=mix(f,np.roll(GM,int(3*math.sin(t)),1),(5,8,7)); return shake(f,t,2,1.05+.012*t)
@nn(6)
def passby(t):
    """a car comes, and passes"""
    hor=250; f=sky(hor)+ground(hor)+TEX[...,None]; f=road(f,hor); k=ez(t/2.5)**2
    if t<2.55: x=485+430*k**2; y=258+130*k; f=lights(f,x,y,5+150*k,3+44*k,(1,.95,.82),1.15)+g(x,y+40,60+300*k,40*k+8,(1,.95,.8),2,.5)
    elif t<5.5: q=ez((t-2.6)/2.6); f=f*(1-.3*math.exp(-(t-2.55)*2))
    return shake(f,t,2)
@nn(8)
def behind(t):
    """headlights come up behind, and her shadow grows along the road"""
    k=ez((t-.3)/3.4); hor=170; f=sky(hor)+ground(hor,(30,29,31),(20,19,20))+TEX[...,None]; f=road(f,hor,480,900); lit=np.clip(1-np.abs(xx-480)/(150+yy*1.15),0,1)*np.clip((yy-hor)/90,0,1); f=f+(lit*(8+150*k))[...,None]*np.array((1,.94,.78),np.float32)
    top=hor+235-215*k; c=480
    def P(u,v): z=(v)/1.0; yv=h+30-(h+30-top)*z; s=1-.62*z; return (c+u*s,yv)
    body=[P(-36,0),P(-30,.32),P(-58,.42),P(-60,.70),P(-30,.80),P(-13,.82),P(-22,.88),P(-20,.96),P(0,1.0),P(20,.96),P(22,.88),P(13,.82),P(30,.80),P(60,.70),P(58,.42),P(30,.32),P(36,0),P(10,0),P(0,.3),P(-10,0)]
    f=mix(f,poly(body,2.2+2*k)*(.15+.75*k),(10,9,9)); return shake(f,t,1.5)
def carsil(x,y,k): return [(x+a*k,y+b*k) for a,b in [(-420,0),(-432,-62),(-405,-108),(-255,-128),(-165,-222),(-130,-236),(130,-236),(165,-222),(275,-128),(395,-106),(432,-60),(425,0),(340,10),(300,60),(220,60),(185,10),(-185,10),(-220,60),(-300,60),(-340,10)]]
def win(x,y,k): return [[(x+a*k,y+b*k) for a,b in p] for p in ([(-212,-130),(-146,-212),(-12,-214),(-12,-130)],[(18,-130),(18,-214),(132,-212),(222,-130)])]
def lotbase(t):
    hor=330; f=sky(hor,(8,11,26),(44,42,62))+ground(hor,(34,32,34),(14,14,16))+TEX[...,None]
    for i in range(16): f=f+g(40+i*62,300+8*math.sin(i*2.1),3.2,120,(1,.75,.4) if i%3 else (.8,.85,1))+g(40+i*62,300+8*math.sin(i*2.1),12,22,(1,.7,.4))
    return f
@nn(8)
def lot(t):
    f=lotbase(t); f=mix(f,poly(carsil(520,430,.62),.8),(9,9,12)); 
    for p in win(520,430,.62): f=mix(f,poly(p,.8),(22,25,38))
    return shake(f,t,1.5,1.04+.03*t/8)
@nn(8)
def torch(t):
    """the officer's torch finds the back window"""
    f=lotbase(t)*.55; f=mix(f,poly(carsil(480,560,1.45),1.2),(12,12,15)); W_=win(480,560,1.45)
    for p in W_: f=mix(f,poly(p,1),(20,23,34))
    k=ez(t/2.3); x=800-500*k+10*math.sin(t*2.2); y=130+190*k+7*math.sin(t*3.1); d=np.hypot(xx-x,(yy-y)*1.15); m=np.clip((125-d)/40+.5,0,1); inside=sum(poly(p,1) for p in W_)
    f=f+(m*(22+95*inside))[...,None]*np.array((1,.95,.78),np.float32)+g(x,y,150,34,(1,.95,.8)); return shake(f,t,3)
@nn(8)
def seat(t):
    """through the side window: the light stops on the back seat"""
    f=np.zeros((h,w,3),np.float32)+np.array((30,33,46),np.float32)+TEX[...,None]*1.3; f=mix(f,poly([(60,150),(900,130),(930,345),(40,365)],4),(70,70,98))
    for k in range(7): x0=130+k*118; f=mix(f,poly([(x0,148),(x0+7,148),(x0+14,358),(x0+5,358)],1.6)*.75,(30,31,44))
    f=mix(f,poly([(20,365),(940,345),(w,470),(0,490)],4),(84,82,112)); f=mix(f,poly([(0,362),(w,342),(w,356),(0,378)],3)*.8,(26,27,38))
    x=620-150*ez(t/2.6)+26*math.sin(t*.9); y=300+9*math.sin(t*1.7); d=np.hypot((xx-x)*.82,(yy-y)*1.1); m=.07+1.35*np.clip((250-d)/170+.25,0,1); f=f*m[...,None]*np.array((1.16,1.04,.82),np.float32)
    fr=1-poly([(70,40),(890,30),(940,h-30),(30,h-20)],5); f=mix(f,fr,(5,5,7)); return shake(f,t,3.5)
STARS=[(rg.uniform(0,w),rg.uniform(0,h),rg.uniform(.6,1.5),rg.uniform(40,170)) for _ in range(120)]; SM=np.zeros((h,w,3),np.float32)
for a_,b_,r_,v_ in STARS: SM+=g(a_,b_,r_,v_/255,(200,210,255))
@nn(9)
def skyup(t):
    """on her back or on her side: only the sky, the wires, the grass at the edge"""
    f=np.zeros((h,w,3),np.float32)+np.array((10,14,32),np.float32)+(yy/h)[...,None]*np.array((20,18,26),np.float32)+SM*.9
    for k in (0,26,60): f=mix(f,poly([(0,150+k),(w,90+k*1.3),(w,92.5+k*1.3),(0,152.5+k)],.8),(4,5,8))
    f=mix(f,poly([(700,0),(716,0),(742,h),(716,h)],1.5),(5,5,8)); s=math.exp(-((t-4.2)/.9)**2); f=f+(np.clip((xx-(-300+500*t*.55))/500,0,1)*s*22)[...,None]*np.array((1,.9,.7),np.float32)
    f=mix(f,np.rot90(np.clip(cv2.resize(GM,(h,w)),0,1),1)[:h,:w]*np.clip((360-xx)/200,0,1),(3,5,5)); return shake(f,t,2.2,1.06)
@nn(9)
def patrol(t):
    """through the windscreen of the patrol car: turning in, and something is standing there"""
    k=ez((t-.3)/5); hor=235; pan=260*(1-ez(t/2.4)); f=sky(hor,(8,11,26),(40,40,60))+ground(hor,(38,35,33),(24,22,21))+TEX[...,None]*1.6
    for i in range(18): f=f+g(30+i*66-pan*.3,hor-22+6*math.sin(i*2.1),2.6,110,(1,.75,.4))+g(30+i*66-pan*.3,hor-22+6*math.sin(i*2.1),10,18,(1,.7,.4))
    lit=sum(np.exp(-(((xx-(480+s*110-pan*.2))/210)**2+((yy-400)/95)**2)) for s in (-1,1)); z=.20+.36*k; cx=520+pan*1.6; f=mix(f,poly(carsil(cx,hor+70*(.35+k),z),.8),(14,14,18))
    for p in win(cx,hor+70*(.35+k),z): f=mix(f,poly(p,.6),(30,33,48))
    f=f+(lit*105)[...,None]*np.array((1,.92,.74),np.float32); f=f+g(cx+405*z,hor+70*(.35+k)-62*z,3+3*k,200*k,(1,.25,.15))
    d=poly([(0,h),(0,455),(250,438),(700,438),(w,455),(w,h)],3); f=mix(f,d,(7,7,9)); f=mix(f,poly([(0,0),(70,0),(0,300)],3)+poly([(w,0),(890,0),(w,300)],3),(5,5,7)); f=f+g(300,470,60,16,(.3,1,.5),2.4,.4); return shake(f,t,2.5,1.05)
@nn(9)
def lampst(t):
    """a street lamp and nobody"""
    f=sky(h,(8,10,22),(26,26,38))+TEX[...,None]; f=mix(f,poly([(0,430),(w,410),(w,h),(0,h)],2),(26,25,27)); f=mix(f,poly([(622,120),(632,120),(636,440),(624,440)],1),(8,8,10)); f=mix(f,poly([(540,112),(634,112),(634,122),(540,126)],1),(8,8,10))
    fl=1 if int(t*9)%23 else .55; c=np.clip(1-np.abs(xx-560)/(26+(yy-122)*.62),0,1)*(yy>122); f=f+(c*np.exp(-(yy-122)/420)*78*fl)[...,None]*np.array((1,.74,.36),np.float32)+g(560,124,9,255*fl,(1,.85,.5))+g(560,124,46,70*fl,(1,.7,.3))+g(560,446,150,70*fl,(1,.72,.35),1.3,.22)
    return shake(f,t,1.2,1.03+.05*t/9)
@nn(9)
def station(t):
    """the door of a police station at night: a blue lamp, light behind glass"""
    z=1+.35*ez(t/6); q=lambda a,b:(480+a*z,290+b*z); f=np.zeros((h,w,3),np.float32)+np.array((20,21,28),np.float32)+TEX[...,None]*1.4; f=mix(f,poly([q(-110,-120),q(110,-120),q(110,260),q(-110,260)],1.5),(10,10,13))
    for a in (-98,8): f=mix(f,poly([q(a,-105),q(a+90,-105),q(a+90,245),q(a,245)],1.5),(224,214,178))
    f=mix(f,poly([q(-98,70),q(98,70),q(98,84),q(-98,84)],1),(40,38,34)); f=f+g(*q(0,70),190*z,46,(1,.94,.74))+g(*q(0,-172),13*z,255,(.35,.6,1))+g(*q(0,-172),80*z,95,(.25,.45,1)); f=f+g(*q(0,262),170*z,60,(1,.92,.7),1.3,.3); return shake(f,t,2,1.03)
BK=[(rg.uniform(0,w),rg.uniform(40,500),rg.uniform(12,34),[(1,.75,.35),(1,.35,.2),(.8,.88,1),(1,.9,.7)][int(rg.integers(0,4))],rg.uniform(-26,26),rg.uniform(.25,.75)) for _ in range(34)]
@nn(9)
def bokeh(t):
    """the lights of a city, out of focus"""
    f=np.zeros((h,w,3),np.float32)+np.array((9,10,18),np.float32)
    for x,y,r,c,v,a in BK:
        X=(x+v*t)%w; d=np.hypot(xx-X,yy-y); m=np.clip((r-d)/2.2,0,1)*(.55+.45*np.clip(d/r,0,1)**3); f=f+(m*a*120)[...,None]*np.array(c,np.float32)
    return shake(f,t,1.5,1.04)
@nn(6)
def black(t): return np.zeros((h,w,3),np.float32)+np.array((7,7,9),np.float32)
@nn(7)
def traffic(t):
    """out of the car and across the road: everything comes at you"""
    hor=230; f=sky(hor)+ground(hor)+TEX[...,None]; f=mix(f,poly([(0,hor+20),(w,hor+20),(w,h),(0,h)],2),(34,34,38))
    for o,y,d,r in ((0,300,1,26),(.75,395,-1,46),(1.5,310,1,30),(2.1,410,-1,54),(2.9,300,1,26),(3.5,400,-1,48),(4.4,310,1,28),(5.2,400,-1,46)):
        q=(t-o)/.85
        if 0<q<1: x=(-150+q*(w+300)) if d>0 else (w+150-q*(w+300)); f=f+g(x,y,r,255,(1,.95,.82),2.2,.8)+g(x-d*90,y,r*1.5,120,(1,.9,.7),4,.5)+g(x,y+40,r*3,40,(1,.95,.8),3,.5)
    for k in range(7): f=mix(f,poly([(k*150+20,352),(k*150+100,352),(k*150+104,358),(k*150+20,358)],.8)*.6,(214,180,70))
    bob=14*abs(math.sin(t*7)); return cv2.warpAffine(shake(f,t,7,1.12),np.float32([[1,0,0],[0,1,bob-7]]),(w,h),borderMode=cv2.BORDER_REFLECT)
@nn(8)
def windows(t):
    """a street at night; one window lights up, then the next"""
    f=sky(h,(8,10,22),(20,20,32))+TEX[...,None]*.7
    for x,w_,y in ((40,380,150),(520,400,120)): f=mix(f,poly([(x,h),(x,y+60),(x+w_/2,y-30),(x+w_,y+60),(x+w_,h)],1.2),(11,11,15))
    for x,y,t0,c in ((170,280,.2,(1,.35,.2)),(660,270,3.2,(1,.85,.45))):
        a=min(1,max(0,(t-t0)*12))*(1 if t-t0>.25 else .6+.4*math.sin(t*60)); m=poly([(x,y),(x+110,y),(x+110,y+120),(x,y+120)],1.5)*a; f=mix(f,m,(np.array(c)*225).tolist())+g(x+55,y+60,80,50*a,c)
        f=mix(f,poly([(x+53,y),(x+57,y),(x+57,y+120),(x+53,y+120)],.8)*a,(30,20,16))
    return shake(f,t,1.2,1.03+.03*t/8)
@nn(8)
def housedoor(t):
    """running for the nearest house; the door opens"""
    z=1+.9*ez(t/3.2); f=sky(h,(8,10,22),(24,24,36))+TEX[...,None]*.7; q=lambda a,b:(480+(a)*z,330+(b)*z+(9*abs(math.sin(t*7)) if t<3 else 0)); f=mix(f,poly([q(-230,210),q(-230,-50),q(0,-165),q(230,-50),q(230,210)],1),(12,12,17)); f=mix(f,poly([(0,q(0,190)[1]),(w,q(0,190)[1]),(w,h),(0,h)],3),(14,16,15))
    for a in (-150,95): f=mix(f,poly([q(a,-10),q(a+55,-10),q(a+55,55),q(a,55)],1),(92,72,40))
    k=ez((t-3.0)/.5); f=mix(f,poly([q(-32,190),q(-32,50),q(32,50),q(32,190)],1),(20,18,20)); f=mix(f,poly([q(32-64*k,190),q(32-64*k,50),q(32,50),q(32,190)],1.5),(255,222,150)); f=f+g(*q(0,120),90*z,130*k,(1,.85,.5))+g(*q(0,230),120*z,70*k,(1,.85,.5),1.3,.4); return f
@nn(8)
def sleepcar(t):
    f=lotbase(t)*.8; f=mix(f,poly(carsil(500,440,.95),1),(10,10,13)); 
    for p in win(500,440,.95): f=mix(f,poly(p,1)*.9,(44,48,66))
    f=f+g(500,210,150,14,(.7,.8,1),2,.6); return shake(f,t,1,1.03+.07*t/8)
@nn(8)
def wagon(t):
    k=ez(t/2.2); f=lotbase(t)*.9; x=-420+900*k; f=mix(f,poly([(x+a*.9,440+b*.9) for a,b in [(-430,0),(-436,-70),(-420,-222),(-380,-236),(130,-236),(165,-222),(275,-128),(395,-106),(432,-60),(425,0),(340,10),(300,60),(220,60),(185,10),(-185,10),(-220,60),(-300,60),(-340,10)]],1),(10,10,13)); f=mix(f,poly([(x-380,390),(x+370,385),(x+372,420),(x-382,425)],1)*.8,(92,56,26)); f=f+g(x+395,372,13,250,(1,.95,.8))+g(x+470,378,70,70,(1,.95,.8),2.4,.6); return shake(f,t,1)
@nn(8)
def handle(t):
    """the inside of a car door; twice it opens, twice it is pulled shut"""
    o=sum(ez((t-a)/.18)*(1-ez((t-a-.55)/.14)) for a in (1.5,3.4)) if t<5 else ez((t-5.0)/.2); f=np.zeros((h,w,3),np.float32)+np.array((20,20,26),np.float32)+TEX[...,None]; f=mix(f,poly([(90,60),(820,60),(850,240),(90,240)],2),(38,44,66)); f=mix(f,poly([(60,250),(880,250),(900,520),(60,520)],3),(32,30,34)); f=mix(f,poly([(600,305),(740,300),(744,322),(604,328)],1.2),(150,150,156)); f=mix(f,poly([(850,0),(850+110*o,0),(900+80*o,h),(880,h)],2),(255,236,190)); f=f+g(900,300,120,150*o,(1,.92,.75)); return shake(f,t,2+6*o,1.06)
@nn(8)
def doorshelter(t):
    k=ez((t-1.2)/.9); f=np.zeros((h,w,3),np.float32)+np.array((16,17,20),np.float32)+TEX[...,None]; f=mix(f,poly([(330,40),(630,40),(630,h),(330,h)],1),(34,36,42)); f=mix(f,poly([(330,40),(330+300*k,40+26*k),(330+300*k,h),(330,h)],1.5),(250,240,214)); f=f+g(330+150*k,300,160,140*k,(1,.96,.85)); fl=poly([(330,h-60),(330+300*k,h-60),(330+560*k,h),(330-120*k,h)],6); f=f+(fl*60*k)[...,None]; return shake(f,t,1.2)
_GR={}
def gravel_base():
    """a ground of small stones seen from the height of a face lying on it: height map -> normals -> perspective"""
    if _GR: return _GR
    r=np.random.default_rng(21); N=1400; H_=np.zeros((N,N),np.float32); A_=np.full((N,N),.5,np.float32); ys,xs=np.mgrid[0:61,0:61].astype(np.float32)
    for _ in range(15000):
        R=r.choice([4,5,7,9,13,19],p=[.3,.26,.2,.13,.08,.03]); x,y=int(r.integers(31,N-31)),int(r.integers(31,N-31)); sx,sy=r.uniform(.75,1.3),r.uniform(.75,1.3); th=r.uniform(0,3.1); u,v=xs-30,ys-30; q=((u*math.cos(th)+v*math.sin(th))/(R*sx))**2+((v*math.cos(th)-u*math.sin(th))/(R*sy))**2; d=np.sqrt(np.clip(1-q**1.35,0,1))*R*.85+r.uniform(0,2); sl=(slice(y-30,y+31),slice(x-30,x+31)); m=(q<1)&(d>H_[sl]); H_[sl]=np.where(m,d,H_[sl]); A_[sl]=np.where(m,r.uniform(.32,1.0),A_[sl])
    H_=cv2.GaussianBlur(H_,(0,0),.8)+r.normal(0,.10,(N,N)).astype(np.float32); gx=cv2.Sobel(H_,cv2.CV_32F,1,0)/8; gy=cv2.Sobel(H_,cv2.CV_32F,0,1)/8
    hor=150; src=np.float32([[-900,0],[2300,0],[905,1180],[495,1180]]); dst=np.float32([[0,hor+2],[w,hor+2],[w,h],[0,h]]); M=cv2.getPerspectiveTransform(src,dst); W_=lambda a:cv2.warpPerspective(a,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    k=np.clip((yy-hor)/(h-hor),0,1); far=lambda a:cv2.GaussianBlur(a,(0,0),2.6); near=lambda a:cv2.GaussianBlur(a,(0,0),3.4)
    def dof(a): f_,n_=far(a),near(a); u=np.clip((.30-k)/.22,0,1); v=np.clip((k-.74)/.24,0,1); return a*(1-u)*(1-v)+f_*u+n_*v
    _GR.update(gx=W_(gx),gy=W_(gy),al=W_(A_),hh=W_(H_),dof=dof,hor=hor,k=k); return _GR
def gravel(t,lx,ly,lz,c,inten,amb=.10,rad=420,fx_=480,fy_=150):
    G=gravel_base(); nz=1/np.sqrt(1+G['gx']**2+G['gy']**2); L=np.array((lx,ly,lz),np.float32); L/=np.linalg.norm(L); dif=np.clip((-G['gx']*L[0]-G['gy']*L[1]+L[2])*nz,0,1); ao=.45+.55*np.clip(G['hh']/9,0,1); fall=np.exp(-(((xx-fx_)/rad)**2+((yy-fy_)/(rad*.95))**2)); sh=G['al']*ao*(dif**1.15)
    f=(sh*fall*inten*255)[...,None]*np.array(c,np.float32)+(G['al']*ao*amb*(.5+.5*nz)*255)[...,None]*np.array((.42,.50,.78),np.float32); f=np.dstack([G['dof'](f[...,i].astype(np.float32)) for i in range(3)]); s_=sky(G['hor'],(8,11,26),(26,28,48)); return np.where((yy>=G['hor'])[...,None],f,s_)
@nn(8)
def gravred(t):
    """her eyes, an inch above the ground: the red light on the stones gets weaker"""
    k=ez(t/5.2); f=gravel(t,.15,-1,.34,(1,.16,.09),1.9*(1-k)+.10,.085,520-120*k,520,165); x=540-20*k; f=lights(f,x,158-4*k,20*(1-k)+2,9*(1-k)+1.2,(1.,.14,.08),1.0); return shake(f,t,2.6,1.06)
@nn(8)
def gravsweep(t):
    """a car goes by: white light runs over the stones, and it is dark again"""
    q=(t-.5)/2.1; x=-500+1950*q; a=math.exp(-((q-.5)/.34)**2); f=gravel(t,(x-480)/300,-.75,.36,(1,.93,.78),2.0*a,.085,430,x,170); f=f+g(x,150,16,255*a,(1,.95,.82),2.4,.7)+g(x,152,90,60*a,(1,.92,.75),2,.5); return shake(f,t,2.6,1.06)
def title():
    """the name of the channel in chalk, lit by a passing car"""
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.text((960,490),'PRECINCT ARCHIVE',font=F(250),fill=255,anchor='mm'); A=np.asarray(im).astype(np.float32)/255*np.clip(chalk.GRAIN+.22,0,1); im=Image.new('L',(W,H),0); ImageDraw.Draw(im).text((960,700),'THE WOMEN WHO GOT AWAY  ·  SAN DIEGO, 1984',font=F(62),fill=255,anchor='mm'); B=np.asarray(im).astype(np.float32)/255*np.clip(chalk.GRAIN+.22,0,1)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); n=12*FPS
    for i in range(n):
        t=i/FPS; x=-300+2700*ez(t/1.5); sw=np.exp(-((X-x)/300)**2)*(1 if t<1.7 else 0); lit=np.clip((x-X)/260,0,1); f=chalk.PAPER*(1+1.6*sw[...,None]); a=A*np.clip(lit*.95+sw,0,1); f=f*(1-a[...,None])+np.array((244,240,228),np.float32)*a[...,None]*(1+.3*sw[...,None]); b=B*ez((t-.8)/.5); f=f*(1-b[...,None])+np.array(YEL,np.float32)*b[...,None]; z=1+.03*t/12; f=cv2.warpAffine(f,np.float32([[z,0,-W*(z-1)/2],[0,z,-H*(z-1)/2]]),(W,H)); yield np.clip(f,0,255).astype(np.uint8)
def frames(n):
    fn,d=N[n]
    for i in range(int(d*FPS)):
        t=i/FPS; f=fn(t); vig=1-.42*(((xx/w-.5)*1.15)**2+((yy/h-.5))**2)*1.8; f=f*vig[...,None]; f=255*(np.clip(f,0,255)/255)**.74*1.04+NO[i%8][...,None]*3.0; f=cv2.resize(np.clip(f,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC); yield f
def job(n,st):
    it=title() if n=='title' else frames(n); o=f'{V}/assets/cards/{n}.mp4'
    if st:
        fr=[f for j,f in enumerate(it) if j%12==0]; k=[int(len(fr)*q) for q in (.08,.3,.6,.9)]; Image.fromarray(np.hstack([cv2.resize(fr[j],(480,270),interpolation=cv2.INTER_AREA) for j in k])).save(f'{V}/assets/cards/{n}.still.jpg'); return n
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for f in it: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    cv2.setNumThreads(1); a=[x for x in sys.argv[1:] if x[0]!='-'] or list(N)+['title']; st='--still' in sys.argv
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(job,a,[st]*len(a)): print(r,end=' ',flush=True)
