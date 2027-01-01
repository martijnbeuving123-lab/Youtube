"""Thumbnail A after the judge: face and drawing larger and together, real wall (from the FBI film), words in their own strip. ~/kvenv/bin/python videos/little/thumb2.py"""
import sys,os,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); V=R+'/videos/little/'; sys.path.insert(0,V); sys.path.insert(0,R+'/tools')
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
from motion import subject_mask; from make_thumbnail import paper,put,D,O
F=lambda s:ImageFont.truetype(R+'/tools/fonts/Anton-Regular.ttf',s); W,H=1280,720
os.system(f"ffmpeg -v error -y -ss 8 -i {V}assets/real/neworleans.mp4 -frames:v 1 /tmp/wall.png"); w=Image.open('/tmp/wall.png').convert('RGB')
wall=w.crop((905,20,1275,228)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); wall=ImageEnhance.Brightness(wall).enhance(1.02)
def face():
    im=Image.open(D+'samuel-little-booking-photos-composite-100619.jpg').convert('RGB'); k=im.width/1500; f=im.crop([int(v*k) for v in (560,285,985,808)])
    m=subject_mask(np.asarray(f)[:,:,::-1].copy()); m=np.asarray(m,dtype='float32'); m=m/m.max(); m=cv2.GaussianBlur(m,(0,0),2.2); m=Image.fromarray((np.clip((m-.42)/.4,0,1)*255).astype('uint8')).resize(f.size)
    a=np.asarray(f).astype(np.float32); a[...,0]*=.93; a[...,1]*=1.10; a[...,2]*=1.14; a=np.clip((a-20)*1.16+22,0,255); f=Image.fromarray(a.astype('uint8')).convert('RGBA'); f.putalpha(m); return f
def make(n,draw,rows,side=False):
    cv=wall.convert('RGBA'); f=face(); h=800; f=f.resize((int(f.width*h/f.height),h),Image.LANCZOS); put(cv,f,W-f.width+6,-22); put(cv,paper(draw,690,-2.5,True,(0,0,1,.86)),16,2)
    d=ImageDraw.Draw(cv); y=606; x=W-690
    for t,c,s in rows:
        l=F(s).getlength(t); d.rounded_rectangle((W/2-l/2-22,y-2,W/2+l/2+22,y+s*1.24),10,fill=(14,14,17,255)); d.text((W/2,y+s*.6),t,font=F(s),fill=c,anchor='mm'); y+=int(s*1.24)
    cv.convert('RGB').save(O+n,quality=94)
make('c.jpg','w_mary_ann',[('HE DREW THE OTHERS',(255,221,45),92)]); make('d.jpg','w_savannah84',[('HE DREW THE OTHERS',(255,221,45),92)]); make('e.jpg','w_tampa',[('HE DREW THE OTHERS',(255,221,45),92)])
