"""Real FBI pictures only. ~/kvenv/bin/python videos/little/make_thumbnail.py"""
import os,sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); V=R+"/videos/little/"; D=V+"assets/img/"; O=V+"thumbs/"; os.makedirs(O,exist_ok=True)
F=lambda s:ImageFont.truetype(R+"/tools/fonts/Anton-Regular.ttf",s); W,H=1280,720
def paper(n,h,a,pin=True,crop=None):
    im=Image.open(D+n+".jpg").convert("RGB")
    if crop: im=im.crop([int(c*s) for c,s in zip(crop,(im.width,im.height)*2)])
    im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS); im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.15)
    f=Image.new("RGB",(im.width+18,h+18),(250,248,242)); f.paste(im,(9,9)); f=f.convert("RGBA")
    if pin: d=ImageDraw.Draw(f); d.ellipse((f.width//2-13,4,f.width//2+13,30),fill=(214,40,36,255)); d.ellipse((f.width//2-7,8,f.width//2+1,16),fill=(255,170,160,255))
    return f.rotate(a,Image.BICUBIC,expand=True)
def put(cv,p,x,y):
    sh=Image.new("RGBA",cv.size,(0,0,0,0)); m=Image.new("L",cv.size,0); m.paste(p.getchannel("A").point(lambda v:v*.6),(x+12,y+16)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(14))); cv.alpha_composite(sh); cv.alpha_composite(p,(max(x,0),max(y,0)),(max(-x,0),max(-y,0)))
def text(d,x,y,rows,s,anchor="l"):
    for r,c in rows:
        d.text((x,y),r,font=F(s),fill=c,stroke_width=max(4,s//22),stroke_fill=(12,12,14),anchor=anchor+"a"); y+=int(s*1.16)
WALL=(206,210,188)
def A(out,draw="w_mary_ann"):
    cv=Image.new("RGBA",(W,H),WALL+(255,)); d=ImageDraw.Draw(cv)
    for y in (230,470): d.line((0,y,W,y),fill=(176,180,158),width=7)
    for k,y in enumerate((0,230,470)):
        for x in range(190+(k%2)*210,W,420): d.line((x,y,x,y+240),fill=(176,180,158),width=7)
    im=Image.open(D+"samuel-little-booking-photos-composite-100619.jpg").convert("RGB"); k=im.width/1500; f=im.crop([int(v*k) for v in (545,262,985,808)]); h=760; f=f.resize((int(f.width*h/f.height),h),Image.LANCZOS)
    sys.path.insert(0,R+"/tools"); from motion import subject_mask; import numpy as np
    m=subject_mask(np.asarray(f)[:,:,::-1].copy()); m=np.asarray(m,dtype="float32"); m=m/m.max() if m.max()>1 else m; m=Image.fromarray((np.clip((m-.45)/.3,0,1)*255).astype("uint8")).resize(f.size).filter(ImageFilter.GaussianBlur(1.2))
    f=ImageEnhance.Brightness(f).enhance(1.14); f=f.convert("RGBA"); f.putalpha(m); put(cv,f,W-f.width+30,-6)
    put(cv,paper(draw,600,-3),70,16); d=ImageDraw.Draw(cv); text(d,36,440,[("HE DREW",(255,255,255)),],120); text(d,36,570,[("THE OTHERS",(255,221,45))],104); cv.convert("RGB").save(out,quality=93)
def B(out,names):
    cv=Image.new("RGBA",(W,H),(66,42,28,255)); w=W//5; i=0
    for r in range(2):
        for c in range(5):
            x,y=c*w+4,r*360+2
            if (r,c) in ((0,2),(1,2)): continue
            p=paper(names[i],342,[-2,1.5,2,-1.5,1,-2,2,-1][i],True,(0,0,1,1)); put(cv,p,x-4,y); i+=1
    d=ImageDraw.Draw(cv); d.rounded_rectangle((2*w-8,150,3*w+12,570),6,fill=(250,248,242)); d.rectangle((2*w+8,166,3*w-4,554),outline=(200,196,184),width=3)
    for r,y,c in (("SHE",190,(20,20,24)),("GOT",300,(20,20,24)),("AWAY",410,(214,40,36))): d.text((2*w+w//2+2,y),r,font=F(104),fill=c,anchor="ma")
    cv.convert("RGB").save(out,quality=93)
def C(out):
    im=Image.open(D+"w_mary_ann.jpg").convert("RGB")
if __name__=="__main__":
    A(O+"a.jpg"); A(O+"a2.jpg","w_atlanta84"); B(O+"b.jpg",["w_mary_ann","w_atlanta84","w_tampa","w_west_memphis","w_savannah84","w_covington","w_plant_city","w_la96w"])
