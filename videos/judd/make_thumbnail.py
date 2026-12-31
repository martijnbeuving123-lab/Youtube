"""Real photographs only, face toned, never redrawn. a: the trial close-up; b: 'Well, here I am', 1939; c: the baggage tag and the face."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/'; W,H=1280,720; ANT=D+'/../../tools/fonts/Anton-Regular.ttf'
def tint(g,lo,hi): g=g[...,None]; return np.array(lo,np.float32)+(np.array(hi,np.float32)-np.array(lo,np.float32))*g
def wall(c1,c2,cx,cy):
    y,x=np.mgrid[0:H,0:W]; k=np.exp(-(((x-cx)/760.)**2+((y-cy)/520.)**2))[...,None]; w=np.array(c1)+(np.array(c2)-np.array(c1))*k; return w+np.random.default_rng(1).normal(0,3,(H,W))[...,None]
def cut(g,rect):
    b=np.repeat((g*255).astype(np.uint8)[...,None],3,2); m=np.zeros(g.shape,np.uint8); a=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(b,m,rect,a,f,6,cv2.GC_INIT_WITH_RECT); k=((m==1)|(m==3)).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(s[1:,4])).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    inv=1-k; n,l,s,_=cv2.connectedComponentsWithStats(inv); 
    for i in range(1,n):
        if s[i,4]<9000: k[l==i]=1
    return cv2.GaussianBlur(k.astype(np.float32),(0,0),2)
POLY=dict(
 p_closeup=(695,1000,[(0,462),(62,420),(120,412),(180,402),(238,402),(232,385),(214,345),(196,335),(170,350),(140,346),(120,320),(124,290),(142,268),(140,235),(134,180),(140,140),(165,90),(205,45),(250,16),(300,6),(350,14),(400,45),(440,90),(470,125),(494,165),(490,250),(498,300),(496,340),(478,364),(442,366),(434,380),(416,408),(446,432),(520,460),(572,488),(612,550),(634,620),(630,760),(628,840),(695,856),(695,1000),(0,1000)]),
 p_hereiam=(748,1000,[(0,330),(40,302),(70,298),(78,290),(52,230),(52,150),(40,115),(80,70),(130,35),(180,16),(280,10),(360,28),(400,60),(430,110),(470,170),(474,210),(466,240),(478,312),(520,298),(580,298),(612,335),(626,365),(604,385),(594,430),(630,490),(654,555),(615,610),(600,672),(748,714),(748,1000),(0,1000)]))
def poly(name,shape):
    w0,h0,P=POLY[name]; h,w=shape; k=np.zeros((h,w),np.uint8); cv2.fillPoly(k,[(np.array(P,np.float32)*[w/w0,h/h0]).astype(np.int32)],1,cv2.LINE_AA); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),2.2); k[:,:110]*=np.linspace(0,1,110)[None]**.8; return k
def person(name,h,box):
    g=cv2.imread(I+name+'.jpg',0).astype(np.float32)/255; a,b,c,d=box; hh,ww=g.shape; g=g[int(b*hh):int(d*hh),int(a*ww):int(c*ww)]; g=cv2.resize(g,None,fx=h/g.shape[0],fy=h/g.shape[0],interpolation=cv2.INTER_AREA if h<g.shape[0] else cv2.INTER_CUBIC); return cv2.GaussianBlur(g,(0,0),1.1)
def paste(can,g,k,x,y,lo=(38,26,30),hi=(255,232,208)):
    h,w=g.shape; x0,x1=max(0,x),min(W,x+w); y0,y1=max(0,y),min(H,y+h); G=tint(np.clip(g**.9,0,1),lo,hi)[y0-y:y1-y,x0-x:x1-x]; K=k[y0-y:y1-y,x0-x:x1-x,None]; can[y0:y1,x0:x1]=can[y0:y1,x0:x1]*(1-K)+G*K
def words(im,rows,x,y,size,cols,st=0):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(ANT,size)
    for i,r in enumerate(rows): d.text((x,y+i*int(size*1.13)),r,font=f,fill=cols[i],stroke_width=st,stroke_fill=(255,250,238))
INK=(22,16,18); RED=(204,16,22)
def a():
    """the whole trial photograph in its own greys; its plain wall is carried on to the left for the words"""
    g=person('p_closeup',1130,(0.0,.012,.985,1)); h,w=g.shape; X=W-w+46; can=np.zeros((H,W),np.float32); sm=cv2.GaussianBlur(g,(0,0),3); col=np.median(sm[60:330,12:70]); n=np.random.default_rng(2).normal(0,.045,(H//2,W//2)).astype(np.float32); can[:]=col+cv2.resize(cv2.GaussianBlur(n,(0,0),1),(W,H))*2
    k=poly('p_closeup',(1147,int(1147*.695)))[13:13+h,:w] if False else np.ones((h,w),np.float32); r=np.linspace(0,1,150)[None]; k[:,:150]=r**1.2
    p=poly('p_closeup',(int(1130/.988),int(w/.985)))[int(1130/.988*.012):][:h,:w]; p=cv2.resize(p,(w,h)); p[:,:70]*=np.linspace(0,1,70)[None]; k=np.ones((h,w),np.float32)
    can[:,X:]=can[:,X:]*(1-k[:H,:W-X])+g[:H,:W-X]*k[:H,:W-X]
    G=np.clip(can,0,1)**.92; im=np.clip(tint(G,(24,20,22),(250,240,222)),0,255); im=Image.fromarray(im.astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,50,2))
    d=ImageDraw.Draw(im); e=X; d.rectangle((0,0,e,H),fill=(255,205,40)); d.rectangle((e,0,e+9,H),fill=INK)
    words(im,['STAY','MAD','OR HANG'],38,84,156,[INK,INK,RED],0); im.save(D+'/thumbs/a.jpg',quality=93)
def c():
    """the two real baggage tags"""
    g=cv2.imread(I+'p_tag1.jpg',0).astype(np.float32)/255; g=cv2.resize(g,(1330,int(g.shape[0]*1330/g.shape[1])))[:,:1280]; can=np.full((H,W),.03,np.float32); y=(H-g.shape[0])//2; can[max(0,y):y+g.shape[0]]=g[max(0,-y):][:H]
    im=Image.fromarray(np.clip(tint(can,(20,16,16),(255,236,200)),0,255).astype(np.uint8)); im.save(D+'/thumbs/c.jpg',quality=93)
a(); c()
S=Image.new('RGB',(1300,370),'white')
for i,n in enumerate('ac'): m=Image.open(f'{D}/thumbs/{n}.jpg'); S.paste(m.resize((640,360)),(i*650,0)); S.paste(m.resize((168,94)),(i*650+470,264))
S.save('/tmp/w/thumbs.png')
