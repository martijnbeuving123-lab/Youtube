"""Objects of the time from the Sears, Roebuck catalogue no. 157 (1928), cut out by hand, set down on the floor of the film's world."""
import os, sys, numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import look
W,H=look.W,look.H
P=dict(trunk=[(36,16),(300,12),(586,10),(588,62),(582,70),(588,300),(575,312),(480,382),(455,382),(40,314),(38,282),(44,270),(42,90),(34,60)],
 trunk3=[(22,72),(210,42),(405,28),(590,52),(604,60),(602,325),(590,330),(225,402),(200,402),(30,335),(28,130),(22,110)],
 hatbox=[(40,180),(60,130),(120,88),(200,68),(320,58),(450,64),(560,100),(612,150),(622,190),(620,440),(600,480),(540,515),(420,540),(300,540),(180,520),(80,480),(36,450),(36,330)],
 suit=[(26,60),(50,40),(130,24),(180,34),(235,45),(245,25),(290,14),(330,20),(370,50),(378,78),(490,96),(610,118),(608,300),(585,440),(490,492),(450,490),(95,378),(22,350),(26,180)])
COL=dict(trunk=((14,24,30),(250,226,170)),trunk3=((44,14,16),(250,222,170)),hatbox=((22,22,28),(240,232,220)),suit=((46,24,12),(236,182,116)))
def obj(n):
    g=cv2.imread(f'{D}/sources/obj/o_{n}.png',0).astype(np.float32); k=g.shape[1]/640; m=np.zeros(g.shape,np.float32); cv2.fillPoly(m,[(np.array(P[n],np.float32)*k).astype(np.int32)],1,cv2.LINE_AA); g=cv2.GaussianBlur(g,(0,0),1.5); g=np.clip((g-45)/165,0,1); lo,hi=[np.array(v,np.float32) for v in COL[n]]; return lo+(hi-lo)*g[...,None],cv2.GaussianBlur(m,(0,0),1.2)
def scene(name,t,items,cx=.5,save=True):
    """items: (object, x centre, y of its foot, width) in fractions of the frame"""
    bg,fl=look.wall(t,77,W*cx); F=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32)
    for n,x,y,w in items:
        c,m=obj(n); s=W*w/c.shape[1]; c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); m=cv2.resize(m,(c.shape[1],c.shape[0])); h,ww=m.shape; ys=np.nonzero(m.max(1)>.5)[0]; bot=ys.max(); X,Y=int(W*x-ww/2),int(H*y-bot); sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(int(W*x),int(H*y)-26),(int(ww*.52),48),0,0,360,1,-1); bg*=(1-cv2.GaussianBlur(sh,(0,0),26)*.7)[...,None]
        x0,x1,y0,y1=max(X,0),min(X+ww,W),max(Y,0),min(Y+h,H); q=m[y0-Y:y1-Y,x0-X:x1-X,None]; f=(.72 if t=='night' else 1.0); F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-q)+c[y0-Y:y1-Y,x0-X:x1-X]*f*q; A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],q[...,0])
    if save: look.save(name,bg,F/np.maximum(A,1e-3)[...,None],A)
    return bg,F,A
S=dict(o_trunks=('sand',[('trunk3',.72,.90,.36),('trunk',.33,.95,.44)]),o_trunks_n=('night',[('trunk3',.70,.90,.36),('trunk',.34,.95,.46)]),o_trunk_n=('night',[('trunk',.52,.96,.56)]),o_trunk=('sand',[('trunk',.5,.96,.56)]),o_trunk3=('plain',[('trunk3',.5,.95,.52)]),o_hatsuit=('plain',[('suit',.36,.93,.40),('hatbox',.70,.95,.27)]),o_hatbox=('night',[('hatbox',.5,.96,.42)]),o_set=('sand',[('trunk3',.76,.86,.30),('trunk',.42,.88,.38),('suit',.16,.95,.26),('hatbox',.63,.97,.19)]),o_court=('court',[('trunk3',.70,.90,.34),('trunk',.33,.95,.44)]))
def leak():
    import drawn
    bg,F,A=scene('x','sand',[('trunk3',.74,.88,.34),('trunk',.36,.92,.46)],save=False); im=cv2.resize(bg*(1-A[...,None])+F,(1920,1080)); a=cv2.resize(A,(1920,1080)); r=np.random.default_rng(2); yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32); nz=cv2.resize(r.standard_normal((12,20)).astype(np.float32),(1920,1080),interpolation=cv2.INTER_CUBIC)
    def fr(s):
        k=drawn.ease(s/4.5); d=((xx-740)/(170+640*k))**2+((yy-1010)/(22+84*k))**2+nz*.28; m=np.clip((1-d)*3,0,1)*(1-a*.9); g=np.clip(1-abs((yy-990+nz*10)/7),0,1)*.6; o=im*(1-m[...,None]*.88)+np.array((96,16,14))*m[...,None]*.75+(m*g)[...,None]*150; return drawn.push(o,s,.10,6)
    drawn.write('leak',7,fr)
if __name__=='__main__':
    for n,(t,i) in S.items(): scene(n,t,i)
    if 'leak' in sys.argv: leak()
