"""Our own drawings, in the world of the film: numbered doors, the key on three walls, the lights that worked, the railway, the calendar, nine votes, the rope, the screen, the torn letter, the box."""
import os, sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import look
I=D+'/assets/img/'; C=D+'/assets/cards/'; W,H,FPS=1920,1080,25; KEY=(240,190,66)
F=lambda n,s: ImageFont.truetype({'b':D+'/../../tools/fonts/BebasNeue-Regular.ttf','s':'/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf','i':'/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'}[n],s)
ease=lambda t: (lambda t:t*t*(3-2*t))(min(max(t,0),1))
def write(out,dur,fn):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',C+out+'.mp4'],stdin=subprocess.PIPE); r=np.random.default_rng(3); g=[r.integers(-5,6,(H,W,1),np.int16) for _ in range(5)]
    for i in range(int(dur*FPS)): p.stdin.write((np.asarray(fn(i/FPS)).astype(np.int16)+g[i%5]).clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def wall(t,seed,cx=W/2,floor=True):
    a,fl=look.wall(t,seed,cx*look.W/W); a=cv2.resize(a.astype(np.float32),(W,H))
    if not floor: a[int(H*.86):]=a[int(H*.86):]/.55
    return a
def text(im,xy,s,f,fill,anchor=None):
    p=Image.fromarray(im.clip(0,255).astype(np.uint8)); ImageDraw.Draw(p).text(xy,s,font=f,fill=fill,anchor=anchor); return np.asarray(p).astype(np.float32)
def push(im,t,z=.05,dur=7): k=1+z*ease(t/dur); M=cv2.getRotationMatrix2D((W/2,H/2),0,k); return cv2.warpAffine(im.astype(np.float32),M,(W,H))
def number(n):
    """a ward door with its number; it opens on the light"""
    t='ward' if n<7 else 'night'; bg=wall(t,50+n); L=np.array(look.LIGHT[t],np.float32); w0=np.array(look.WALL[t],np.float32); x0,x1,y0,y1=720,1200,130,930; f=F('b',210)
    leaf=np.zeros((y1-y0,x1-x0,3),np.float32); leaf[:]=w0*1.35+14; h,w=leaf.shape[:2]
    for a,b in ((.38,.52),(.58,.93)): cv2.rectangle(leaf,(60,int(a*h)),(w-60,int(b*h)),(w0*.95).tolist(),7,cv2.LINE_AA)
    leaf=text(leaf,(w/2,int(.19*h)),str(n),f,(250,246,232),'mm') if n else leaf; cv2.circle(leaf,(w-46,int(.55*h)),19,KEY,-1,cv2.LINE_AA); yy,xx=np.mgrid[0:H,0:W]
    def fr(s):
        k=ease((s-.55)/.8); im=bg.copy()
        if k>0:
            sp=np.zeros((H,W),np.float32); cv2.fillPoly(sp,[np.array([(x0,y1),(x0+int((x1-x0)*k),y1),(x0+int((x1-x0+260)*k),H+20),(x0-230,H+20)])],1); im+=L*(cv2.GaussianBlur(sp,(0,0),14)*.7*k)[...,None]
        im[y0-20:y1,x0-20:x1+20]=w0*1.75+18; q=np.clip(1-((xx[y0:y1,x0:x1]-960)/420.)**2,0,1)[...,None]; im[y0:y1,x0:x1]=(L*(.55+.45*q) if t=='ward' else np.array((26,52,70))*(.7+.5*q))*min(1,.12+k*1.1)
        c=math.cos(k*1.25); sx=max(.04,c); dy=int(70*math.sin(k*1.25)); P=np.float32([(x0,y0),(x0+(x1-x0)*sx,y0-dy*.6),(x0+(x1-x0)*sx,y1+dy),(x0,y1)]); M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),P); a=cv2.warpPerspective(np.ones((h,w),np.float32),M,(W,H)); im=im*(1-a[...,None])+cv2.warpPerspective(leaf*(1-.35*k),M,(W,H))*a[...,None]
        return push(im,s,.06,3)
    write(f'n{n}' if n else 'door_open',3.2,fr)
def keyshape(s):
    m=np.zeros((int(300*s),int(760*s)),np.uint8); c=lambda *p:[tuple(int(v*s) for v in q) for q in p]
    cv2.circle(m,c((150,150))[0],int(120*s),255,-1,cv2.LINE_AA); cv2.circle(m,c((150,150))[0],int(66*s),0,-1,cv2.LINE_AA); a,b=c((250,126),(700,174)); cv2.rectangle(m,a,b,255,-1)
    for x,h in ((560,86),(610,60),(655,96)): a,b=c((x,170),(x+30,170+h)); cv2.rectangle(m,a,b,255,-1)
    a,b=c((275,108),(305,192)); cv2.rectangle(m,a,b,255,-1); return m.astype(np.float32)/255
def key(out,t,seed):
    bg=wall(t,seed,floor=False); m=keyshape(1.5); h,w=m.shape; big=np.zeros((H,W),np.float32); x,y=(W-w)//2,(H-h)//2+30; big[y:y+h,x:x+w]=m; R=cv2.getRotationMatrix2D((W/2,H/2),-14,1); big=cv2.warpAffine(big,R,(W,H)); sh=cv2.GaussianBlur(np.roll(big,(34,26),(0,1)),(0,0),18)*.6; e=cv2.GaussianBlur(big,(0,0),5); rel=np.clip((np.roll(e,(-3,-3),(0,1))-np.roll(e,(3,3),(0,1)))*2.2,-.5,.6); xx=np.mgrid[0:H,0:W][1]
    base=np.array(KEY,np.float32)*(1+rel[...,None]); bg=bg*(1-sh[...,None])
    def fr(s): gl=np.exp(-((xx-(-200+s*620))/170.)**2)[...,None]; return push(bg*(1-big[...,None])+(base*(.72+.5*gl)+40*gl)*big[...,None],s,.08,6)
    write(out,7,fr)
def lights():
    """the real house, darkened; then its windows are lit, all at once"""
    r=lambda n: cv2.resize(cv2.imread(I+n)[...,::-1],(W,H)).astype(np.float32); a,b=r('c_dup_n.jpg'),r('c_dup_lit.jpg'); c,d=r('c_dup_nz.jpg'),r('c_dup_litz.jpg')
    write('lights',6,lambda s: push(a if s<.55 else b,s,.10,6)); write('lightsoff',5,lambda s: push(d if s<1.0 else c,s,.08,5))
P=dict(phx=(33.45,-112.07),yum=(32.72,-114.62),la=(34.04,-118.23),mar=(33.0,-112.6),gila=(32.94,-113.3),wel=(32.7,-113.95),nil=(33.24,-115.5),ind=(33.72,-116.2),ban=(33.93,-116.9),col=(34.06,-117.4))
_m={}
def mapbg():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from mpl_toolkits.basemap import Basemap
    fig=plt.figure(figsize=(19.2,10.8),dpi=100); ax=fig.add_axes([0,0,1,1]); m=Basemap(ax=ax,projection='merc',llcrnrlat=31.55,urcrnrlat=35.55,llcrnrlon=-119.6,urcrnrlon=-111.2,resolution='i',fix_aspect=False); m.drawmapboundary(fill_color='#0f2c3a',linewidth=0); m.fillcontinents(color='#b07442',lake_color='#0f2c3a'); m.drawcoastlines(color='#ffe2aa',linewidth=2); m.drawstates(color='#7a4a28',linewidth=2.4); m.drawcountries(color='#7a4a28',linewidth=2.4)
    fig.canvas.draw(); a=np.asarray(fig.canvas.buffer_rgba())[...,:3].astype(np.float32).copy(); inv=ax.transData; pts={k:(lambda q:(q[0],H-q[1]))(inv.transform(m(lo,la))) for k,(la,lo) in P.items()}; plt.close(fig); r=np.random.default_rng(1); return a+(cv2.resize(r.standard_normal((27,48)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*5)[...,None],pts
def along(p,u):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])]; s=u*sum(L)
    for (a,b),l in zip(zip(p,p[1:]),L):
        if s<=l: return a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l
        s-=l
    return p[-1]
def route(out,ks,names,dur,cen,z,note,night=False):
    bg,q=mapbg(); bg=bg*np.array([.35,.55,.75]) if night else bg; pts=[q[k] for k in ks]
    for a,b in zip([q[k] for k in ('phx','mar','gila','wel','yum','nil','ind','ban','col')],[q[k] for k in ('mar','gila','wel','yum','nil','ind','ban','col','la')]): cv2.line(bg,tuple(map(int,a)),tuple(map(int,b)),(70,40,26) if not night else (120,150,160),5,cv2.LINE_AA)
    for k,t,dx,dy,an in names: cv2.circle(bg,tuple(map(int,q[k])),12,(255,246,226),-1,cv2.LINE_AA); bg=text(bg,(q[k][0]+dx,q[k][1]+dy),t,F('b',64),(255,246,226),an)
    def fr(s):
        im=bg.copy(); k=ease(s/dur*1.12); tr=np.array([along(pts,k*j/50) for j in range(51)],np.int32); cv2.polylines(im,[tr],False,KEY,9,cv2.LINE_AA); cv2.circle(im,tuple(tr[-1].tolist()),17,(255,250,236),-1,cv2.LINE_AA); w,h=W/z,H/z; x=min(max(cen[0]-w/2,0),W-w); y=min(max(cen[1]-h/2,0),H-h); M=np.float32([[z,0,-x*z],[0,z,-y*z]]); im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC); return text(im,(60,H-70),note,F('i',34),(255,240,214))
    write(out,dur,fr)
def cal(out,marks,cross,title='APRIL 1933',first=6,days=30):
    """April 1933 began on a Saturday"""
    im=wall('court',9,floor=False); x0,y0,x1,y1=430,90,1490,1000; sh=np.zeros((H,W),np.float32); cv2.rectangle(sh,(x0+20,y0+30),(x1+20,y1+30),1,-1); im*=(1-cv2.GaussianBlur(sh,(0,0),24)*.55)[...,None]; im[y0:y1,x0:x1]=(246,236,212); im[y0:y0+150,x0:x1]=(120,30,34); im=text(im,(960,y0+80),title,F('b',120),(255,244,226),'mm'); cw=(x1-x0)/7
    for i,d in enumerate('SMTWTFS'): im=text(im,(x0+cw*(i+.5),y0+190),d,F('b',52),(130,90,70),'mm')
    pos={}
    for d in range(1,days+1): c=(d+first-1)%7; r=(d+first-1)//7; pos[d]=(x0+cw*(c+.5),y0+270+r*102); im=text(im,pos[d],str(d),F('b',78),(44,34,34),'mm')
    def fr(s):
        a=im.copy()
        for i,(d,col) in enumerate(marks):
            k=ease((s-.3-i*1.0)/.6)
            if k>0: cv2.ellipse(a,tuple(map(int,pos[d])),(62,50),-8,0,int(360*k),col,8,cv2.LINE_AA)
        for i,d in enumerate(cross):
            k=ease((s-.9-i*1.0)/.4); x,y=map(int,pos[d])
            if k>0: cv2.line(a,(x-50,y-40),(int(x-50+100*k),int(y-40+80*k)),(40,30,34),9,cv2.LINE_AA)
        return push(a,s,.07,7)
    write(out,8,fr)
def votes():
    im=wall('court',12); f=F('b',150)
    def fr(s):
        a=im.copy()
        for i in range(12):
            x=250+(i%6)*284; y=250+(i//6)*380; k=ease((s-.25-i*.13)/.25); on=i<9; c=np.array((250,238,214) if on else (30,14,18),np.float32); b=np.array((92,40,42),np.float32); c=b+(c-b)*k; cv2.circle(a,(x,y),62,c.tolist(),-1,cv2.LINE_AA); cv2.ellipse(a,(x,y+175),(105,95),0,180,360,c.tolist(),-1,cv2.LINE_AA)
        if s>2: a=text(a,(W/2,H-92),'9  :  3',f,(255,244,226),'mm')
        return a
    write('votes',5,fr)
def rope():
    im=wall('night',21,1300); im[80:300,1180:1420]=np.array((236,214,150)); cv2.rectangle(im,(1180,80),(1420,300),(120,150,160),12); cv2.line(im,(1300,80),(1300,300),(120,150,160),8)
    for yy in (430,690): cv2.rectangle(im,(1190,yy),(1410,yy+170),(16,34,46),-1); cv2.rectangle(im,(1190,yy),(1410,yy+170),(60,92,104),8)
    def fr(s):
        a=im.copy(); k=ease(s/2.2); n=int(60*k); pts=[(1230+14*math.sin(j*.5+s*1.2)*(j/60),300+j*10.6) for j in range(n+1)]
        if len(pts)>1: cv2.polylines(a,[np.array(pts,np.int32)],False,(238,226,198),13,cv2.LINE_AA)
        for j in range(6,n,9): cv2.circle(a,tuple(map(int,pts[j])),13,(238,226,198),-1,cv2.LINE_AA)
        if s>1.6: q=ease((s-1.6)/.6); a=a*(1-q)+text(a,(420,470),'48 FEET',F('b',240),(255,246,226))*q
        return push(text(a,(60,H-70),'Our drawing',F('i',34),(200,214,214)),s,.05,6)
    write('rope',7,fr)
def screen():
    bg=wall('ward',31,floor=False); x0,y0,x1,y1=520,120,1400,960; win=np.zeros((H,W,3),np.float32); win[:]=(10,26,40); yy,xx=np.mgrid[0:H,0:W]; win+=np.exp(-(((xx-1150)/300.)**2+((yy-300)/220.)**2))[...,None]*np.array((60,90,110)); mesh=(((xx%22)<4)|((yy%22)<4)).astype(np.float32); hx0,hy0,hx1,hy1=762,430,1158,826; hole=(xx>hx0)&(xx<hx1)&(yy>hy0)&(yy<hy1)
    def fr(s):
        a=bg.copy(); k=ease((s-2.2)/.8); m=mesh.copy(); m[hole]=0; v=win*(1-m[...,None])+np.array((150,170,160))*m[...,None]
        pm=np.where(hole,mesh,0).astype(np.float32); M=cv2.getRotationMatrix2D((960,628),-18*k,1); M[1,2]+=900*k*k; pm=cv2.warpAffine(pm,M,(W,H)); v=v*(1-pm[...,None])+np.array((150,170,160))*pm[...,None]
        for i in range(18):
            t=i/18*4; e=int(t); u=t-e; c=[(hx0+(hx1-hx0)*u,hy0),(hx1,hy0+(hy1-hy0)*u),(hx1-(hx1-hx0)*u,hy1),(hx0,hy1-(hy1-hy0)*u)][e]
            if s>.2+i*.07 and k<.05: cv2.circle(v,tuple(map(int,c)),12,(236,150,160),-1,cv2.LINE_AA)
        a[y0:y1,x0:x1]=v[y0:y1,x0:x1]; cv2.rectangle(a,(x0,y0),(x1,y1),(214,232,214),24); return push(text(a,(60,H-70),'Our drawing',F('i',34),(30,54,50)),s,.05,6)
    write('screen',6,fr)
def page(w,h,seed,lines):
    r=np.random.default_rng(seed); p=np.zeros((h,w,3),np.float32); p[:]=(244,232,204); p+=cv2.resize(r.standard_normal((h//40,w//40)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]*4
    for i in range(lines):
        y=70+i*(h-120)/lines; x=60; pts=[]
        while x<w-60-(r.random()*300 if i%7==6 else 0): pts.append((x,y+r.normal(0,8)-(16 if r.random()<.18 else 0))); x+=9; 
        run=[]; 
        for q in pts:
            run.append(q)
            if len(run)>r.integers(4,11): cv2.polylines(p,[np.array(run,np.int32)],False,(52,50,86),3,cv2.LINE_AA); run=[]
    return p
def torn(out='torn',back=False):
    bg=wall('court',41,floor=False); p=page(1120,900,5,13); h,w=p.shape[:2]; r=np.random.default_rng(8); gx,gy=4,3; X=[[(j*w/gx+(r.normal(0,28) if 0<j<gx else 0),i*h/gy+(r.normal(0,26) if 0<i<gy else 0)) for j in range(gx+1)] for i in range(gy+1)]; T=[]
    for i in range(gy):
        for j in range(gx):
            P=np.array([X[i][j],X[i][j+1],X[i+1][j+1],X[i+1][j]],np.int32); m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[P],1,cv2.LINE_AA); T.append((m,P.mean(0),r.normal(0,1,2)*(560,320),r.normal(0,60)))
    def fr(s):
        a=bg.copy()
        for n,(m,c,o,rot) in enumerate(T):
            k=1-ease((s-1.0-n*.05)/.9) if back else ease((s-.2-n*.12)/1.3); R=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),rot*(1-k),1); R[0,2]+=(W-w)/2+o[0]*(1-k); R[1,2]+=(H-h)/2+o[1]*(1-k); q=cv2.warpAffine(m,R,(W,H)); sh=cv2.blur(np.roll(q,(12,9),(0,1)),(25,25))*.4; a*=(1-sh*(1-q))[...,None]; a=a*(1-q[...,None])+cv2.warpAffine(p,R,(W,H))*q[...,None]
        return push(text(a,(60,H-60),'Our drawing',F('i',34),(255,230,214)),s,.05,7)
    write(out,7,fr)
def box(out,opening):
    """a wall of safe-deposit boxes"""
    bg=np.zeros((H,W,3),np.float32); r=np.random.default_rng(4); f=F('b',40); cw,ch=320,216
    for j in range(5):
        for i in range(6): x,y=i*cw,j*ch; bg[y+6:y+ch-6,x+6:x+cw-6]=np.array((92,100,112))*(1+r.normal(0,.05)); cv2.rectangle(bg,(x+22,y+22),(x+cw-22,y+ch-22),(66,72,84),4); cv2.circle(bg,(x+cw//2,y+ch//2+18),15,(30,34,42),-1,cv2.LINE_AA); bg=text(bg,(x+cw/2,y+62),str(301+j*6+i),f,(214,216,214),'mm')
    yy,xx=np.mgrid[0:H,0:W]; bg*=np.clip(1.25-(((xx-960)/900.)**2+((yy-540)/620.)**2)**.5*.8,.25,1.2)[...,None]; x,y=2*cw,2*ch; pg=cv2.resize(page(560,360,9,8),(250,150)); lf=bg[y:y+ch,x:x+cw].copy()
    ks=keyshape(.42); ks=cv2.flip(ks,1); kh,kw=ks.shape
    def fr(s):
        a=bg.copy(); k=ease((s-1.5)/1.0) if opening else 0
        if k>0: a[y+6:y+ch-6,x+6:x+cw-6]=(14,16,22); a[y+40:y+190,x+36:x+286]=pg*(.5+.5*k); P=np.float32([(x,y),(x+cw*max(.05,math.cos(k*1.4)),y-46*k),(x+cw*max(.05,math.cos(k*1.4)),y+ch+46*k),(x,y+ch)]); M=cv2.getPerspectiveTransform(np.float32([(0,0),(cw,0),(cw,ch),(0,ch)]),P); q=cv2.warpPerspective(np.ones((ch,cw),np.float32),M,(W,H)); a=a*(1-q[...,None])+cv2.warpPerspective(lf*.8,M,(W,H))*q[...,None]
        if k<.02:
            q=ease(s/.9) if opening else 1-ease((s-1.2)/1.0); kx,ky=int(x+cw/2-24+(1-q)*760),y+ch//2+18-kh//2
            if kx<W-10: e=min(kx+kw,W); m=ks[:,:e-kx,None]; a[ky:ky+kh,kx:e]=a[ky:ky+kh,kx:e]*(1-m)+np.array(KEY)*m
        return push(a,s,.35 if opening else .12,7)
    write(out,8,fr)
J={**{f'n{i}':(number,i) for i in range(1,8)},'key_sand':(key,'key_sand','sand',61),'key_ward':(key,'key_ward','ward',62),'key_plain':(key,'key_plain','plain',63),'lights':(lights,),
 'map_la':(route,'map_la',['phx','mar','gila','wel','yum','nil','ind','ban','col','la'],[('phx','PHOENIX',-10,34,'rt'),('la','LOS ANGELES',20,-74,'lt'),('yum','YUMA',0,30,'mt')],7,(960,560),1.0,'Our map. The line runs from Phoenix to Los Angeles.'),
 'map_yuma':(route,'map_yuma',['phx','mar','gila','wel','yum'],[('phx','PHOENIX',-10,-96,'rt'),('yum','YUMA',0,30,'mt')],7,(1420,640),1.7,'Our map',True),
 'cal6':(cal,'cal6',[(6,(200,30,30)),(21,(200,30,30))],[]),'cal21':(cal,'cal21',[(21,(200,30,30))],[14]),'cal_feb':(cal,'cal_feb',[(17,(200,30,30))],[],'FEBRUARY 1933',3,28),'torn_r':(torn,'torn_r',True),'door_open':(number,0),'cal28':(cal,'cal28',[(28,(200,30,30))],[21]),'cal14':(cal,'cal14',[(21,(200,30,30)),(14,(40,60,120))],[]),'votes':(votes,),'rope':(rope,),'screen':(screen,),'torn':(torn,),'box_open':(box,'box_open',True),'box_shut':(box,'box_shut',False)}
if __name__=='__main__':
    for n in sys.argv[1:] or list(J): f,*a=J[n]; f(*a); print(n,flush=True)
