"""The look of this film: doors. Portraits stand in a lit doorway in a dark wall, places fill the frame, cuttings hang on the wall. Colours: night (teal), sand (Arizona by day),
ward (the hospital, pale green), court (oxblood), plain. Yellow belongs to the key and to the marked line. Real photographs, toned, never redrawn. Writes assets/img/c_<name>.jpg (+ .bg.jpg / .fg.png)."""
import os, sys, zlib, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/'; W,H=2112,1188
TON=dict(night=((6,14,28),(150,200,214)),sand=((46,26,18),(255,238,206)),ward=((14,34,34),(226,242,226)),court=((34,14,18),(250,234,214)),plain=((20,20,24),(246,240,228)))
WALL=dict(night=(18,44,58),sand=(176,116,66),ward=(70,112,104),court=(96,34,36),plain=(62,66,76)); LIGHT=dict(night=(150,196,190),sand=(255,226,170),ward=(214,240,214),court=(246,206,160),plain=(230,226,210))
def duo(g,t): lo,hi=[np.array(v,np.float32) for v in TON[t]]; return lo+(hi-lo)*g[...,None]
def grey(n,box=None):
    g=cv2.imread(I+n+'.jpg',0).astype(np.float32)/255
    if box: h,w=g.shape; g=g[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]
    return g
def wall(t,seed,cx,sp=.55):
    r=np.random.default_rng(seed); n=cv2.resize(r.standard_normal((22,39)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*4+cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1)*6; y,x=np.mgrid[0:H,0:W].astype(np.float32); base=np.array(WALL[t],np.float32); fl=H*.86
    a=(base+n[...,None])*(1-.45*((x/W-.5)*2)**2)[...,None]*np.where(y<fl,1,.55)[...,None]; g=np.exp(-(((x-cx)/620)**2+((y-H*.45)/620)**2)); return a*(.62+.6*g[...,None]),fl
def save(n,bg,F=None,A=None):
    b=I+'c_'+n
    if F is None:
        for e in ('.bg.jpg','.fg.png'):
            if os.path.exists(b+e): os.remove(b+e)
        cv2.imwrite(b+'.jpg',bg[...,::-1].clip(0,255).astype(np.uint8),[1,93]); return
    cv2.imwrite(b+'.bg.jpg',bg[...,::-1].clip(0,255).astype(np.uint8),[1,93]); cv2.imwrite(b+'.fg.png',np.dstack([F[...,::-1],A*255]).clip(0,255).astype(np.uint8),[16,3]); cv2.imwrite(b+'.jpg',(bg*(1-A[...,None])+F*A[...,None])[...,::-1].clip(0,255).astype(np.uint8),[1,90])
def full(n,src,t,fx=.5,fy=.4,z=1.0,dark=1.0,lit=None,box=None):
    g=grey(src,box); h,w=g.shape; s=max(W/w,H/h)*z; g=cv2.resize(g,(int(w*s)+1,int(h*s)+1),interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA); h,w=g.shape; x=int(np.clip(fx*w-W/2,0,w-W)); y=int(np.clip(fy*h-H/2,0,h-H)); g=g[y:y+H,x:x+W]
    yy,xx=np.mgrid[0:H,0:W]; v=1-.32*(((xx/W-.5)*2)**2+((yy/H-.5)*2)**2)/1.4; a=duo(np.clip(g,0,1)**(1 if dark==1 else 1.25),t)*v[...,None]*dark
    for (x0,y0,x1,y1) in (lit or []):
        m=np.zeros((H,W),np.float32); cv2.rectangle(m,(int(x0*W),int(y0*H)),(int(x1*W),int(y1*H)),1,-1); gl=cv2.GaussianBlur(m,(0,0),70)*.8; a=a+np.array([255,196,84.])*(m*(.35+.6*g))[...,None]+np.array([255,176,70.])*gl[...,None]*.5
    save(n,a)
def door(n,src,t,side='c',box=None,leaf=1):
    g=grey(src,box); h,w=g.shape
    if w/h<.55: g=g[:int(w/.55)]
    if w/h>.92: d=int((w-h*.92)/2); g=g[:,d:w-d]
    h,w=g.shape; oh=int(H*.80); s=oh/h; g=cv2.resize(g,(int(w*s),oh),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); ow=g.shape[1]; cx=int(W*dict(c=.5,l=.36,r=.64)[side]); bg,fl=wall(t,zlib.crc32(n.encode())%9999,cx); y0=int(fl)-oh; x0=cx-ow//2
    sp=np.zeros((H,W),np.float32); cv2.fillPoly(sp,[np.array([(x0,int(fl)),(x0+ow,int(fl)),(x0+ow+260,H+40),(x0-260,H+40)])],1); sp=cv2.GaussianBlur(sp,(0,0),16); yy=np.mgrid[0:H,0:W][0]; L=np.array(LIGHT[t],np.float32); bg=bg+L*(sp*np.clip(1-(yy-fl)/(H-fl)*.6,0,1)*.62)[...,None]
    F=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32); f=22; fr=np.array(WALL[t],np.float32)*1.75+18; F[y0-f:int(fl),x0-f:x0+ow+f]=fr; A[y0-f:int(fl),x0-f:x0+ow+f]=1; F[y0-f:y0-f+5,x0-f:x0+ow+f]=fr*1.25; F[y0:int(fl),x0:x0+ow]=duo(np.clip(g,0,1),'plain' if t in('night','plain') else t); 
    if leaf:                                                                       # the open door, hinged on the far side
        hx=x0-f if side!='l' else x0+ow+f; dx=-(150) if side!='l' else 150; P=np.array([(hx,y0-f+4),(hx+dx,y0-f-34),(hx+dx,int(fl)+58),(hx,int(fl))]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[P],1,cv2.LINE_AA); q=m>0; c=np.array(WALL[t],np.float32)*1.05+10; F[q]=c; A[q]=1
        for u,v in ((.08,.42),(.54,.92)):
            Q=np.array([(hx+dx*.2,y0+(oh)*u),(hx+dx*.8,y0-14+(oh)*u),(hx+dx*.8,y0+20+(oh)*v),(hx+dx*.2,y0+(oh)*v)],np.int32); cv2.polylines(F,[Q],True,(c*.72).tolist(),4,cv2.LINE_AA)
        kx,ky=int(hx+dx*.88),int(y0+oh*.5); cv2.circle(F,(kx,ky),13,(236,186,70),-1,cv2.LINE_AA)
    save(n,bg,F,A)
def cut(n,src,t,box=(0,0,1,1)):
    im=cv2.imread(I+src+'.jpg')[...,::-1].astype(np.float32); h,w=im.shape[:2]; im=im[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]; s=min(W*.86/im.shape[1],H*.86/im.shape[0]); im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); z=zlib.crc32(n.encode()); bg,_=wall(t,z%9999,W/2); bg[int(H*.86):]=bg[int(H*.86):]/.55
    h,w=im.shape[:2]; rot=(1 if z&1 else -1)*(.5+(z>>3)%10/11); M=cv2.getRotationMatrix2D((w/2,h/2),rot,1); M[0,2]+=W/2-w/2; M[1,2]+=H/2-h/2; F=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); A=cv2.warpAffine(np.ones((h,w),np.float32),M,(W,H)); sh=cv2.GaussianBlur(np.roll(A,(24,16),(0,1)),(0,0),20)*.5; save(n,bg*(1-sh[...,None]),F,A)
N={}
def add(f,*a,**k): N[a[0]]=(f,a,k)
sys.path.insert(0,D); import plates_list
if __name__=='__main__':
    want=sys.argv[1:]; J=[v for k,v in N.items() if not want or k in want]
    with ProcessPoolExecutor(2) as e:
        for x in [e.submit(f,*a,**k) for f,a,k in J]:
            try: x.result()
            except Exception as q: print('ERR',repr(q))
    print(len(J))
