"""The real house, 2025 (CC BY 4.0, Truecrimenoirwithalyssa, Wikimedia Commons): by day, darkened, and with its windows lit."""
import os,sys,numpy as np,cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import look
W,H=look.W,look.H; g=cv2.imread(D+'/sources/pics/duplex.jpg')[...,::-1].astype(np.float32); R=[(.25,.403,.363,.523),(.469,.403,.523,.523),(.585,.403,.638,.562),(.70,.416,.755,.49)]
def make(n,c,mode):
    x0,y0,w=c; h=w*9/16; a=cv2.resize(g[int(y0):int(y0+h),int(x0):int(x0+w)],(W,H),interpolation=cv2.INTER_CUBIC); a=a+.8*(a-cv2.GaussianBlur(a,(0,0),3)); yy,xx=np.mgrid[0:H,0:W]
    if mode!='day':
        l=a.mean(-1)/255; sky=np.clip((a[...,2]-a[...,0])/60,0,1)*(yy<H*.55); l=l*(1-.75*np.clip(sky,0,1)); v=1-.45*(((xx/W-.5)*2)**2+((yy/H-.5)*2)**2)/1.6; n0=np.array((8,18,34),np.float32)+np.array((92,140,160),np.float32)*(np.clip(l,0,1)**1.35)[...,None]; a=n0*v[...,None]*.8
        if mode=='lit':
            for (p,q,r,s) in R:
                m=np.zeros((H,W),np.float32); X=lambda f:int((f*1280-x0)/w*W); Y=lambda f:int((f*954-y0)/h*H); cv2.rectangle(m,(X(p),Y(q)),(X(r),Y(s)),1,-1); src=cv2.resize(g[int(y0):int(y0+h),int(x0):int(x0+w)],(W,H)).mean(-1)/255; gl=cv2.GaussianBlur(m,(0,0),60)
                a+=np.array((255,206,104.))*(m*(.62+.7*src))[...,None]+np.array((255,176,80.))*(gl*.55)[...,None]
    look.save(n,a)
wide=(0,70,1280); zoom=(330,250,760); make('dup',wide,'day'); make('dup_z',zoom,'day'); make('dup_n',wide,'n'); make('dup_nz',zoom,'n'); make('dup_lit',wide,'lit'); make('dup_litz',zoom,'lit'); make('dup_side',(210,300,560),'n')
