import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
IMG="/home/user/Youtube/videos/road-hill/assets/img/"
W,H=1280,720
random.seed(4)
# dark teal grunge background
bg=Image.new("RGB",(W,H),(14,38,42))
noise=Image.effect_noise((W,H),40).convert("L")
bg=Image.composite(Image.new("RGB",(W,H),(24,58,62)),bg,noise.point(lambda v:int(v*0.45)))
vig=Image.radial_gradient("L").resize((W*2,H*2)).crop((W//2,H//2,W*3//2,H*3//2))
bg=Image.composite(Image.new("RGB",(W,H),(4,10,12)),bg,vig.point(lambda v:min(255,int(v*1.1))))
def sepia(im,c=1.25):
    g=ImageOps.grayscale(im); g=ImageEnhance.Contrast(g).enhance(c)
    return ImageOps.colorize(g,(20,14,10),(242,214,170))
def fade_mask(size,left=0.25,bottom=0.0,top=0.0,right=0.0):
    w,h=size;m=Image.new("L",size,255);d=ImageDraw.Draw(m)
    for x in range(int(w*left)): d.line([(x,0),(x,h)],fill=int(255*x/(w*left)))
    if right:
        for x in range(int(w*right)): d.line([(w-1-x,0),(w-1-x,h)],fill=min(255,int(255*x/(w*right))))
    return m.filter(ImageFilter.GaussianBlur(6))
# Eiffel Tower top-right, faded
e=sepia(Image.open(IMG+"plan_upper.jpg").convert("RGB")).resize((420,435))
e=ImageEnhance.Brightness(e).enhance(0.55)
m=Image.new("L",e.size,0);dm=ImageDraw.Draw(m);dm.ellipse((-60,-40,520,470),fill=120);m=m.filter(ImageFilter.GaussianBlur(50))
bg.paste(e,(900,-10),m)
# main subject: 1906 profile portrait
p=Image.open(IMG+"house_engraving.jpg").convert("RGB")
p=sepia(p,1.35)
from PIL import ImageChops
g=Image.radial_gradient("L").resize((p.width*2,p.height*2)).crop((int(p.width*0.35),int(p.height*0.25),int(p.width*1.35),int(p.height*1.25)))
p=Image.composite(ImageEnhance.Brightness(p).enhance(0.45),p,g.point(lambda v:min(255,int(v*1.3))))
ph=740; pw=int(p.width*ph/p.height); p=p.resize((pw,ph))
mask=fade_mask(p.size,left=0.25,right=0.4)
tg=Image.new("L",p.size,255); tdd=ImageDraw.Draw(tg)
for yy in range(int(p.height*0.18)): tdd.line([(0,yy),(p.width,yy)],fill=int(255*yy/(p.height*0.18)))
for yy in range(int(p.height*0.12)): tdd.line([(0,p.height-1-yy),(p.width,p.height-1-yy)],fill=int(255*yy/(p.height*0.12)))
from PIL import ImageChops
mask=ImageChops.multiply(mask,tg)
bd=ImageDraw.Draw(mask)
bg.paste(p,(500,-10),mask)
# mugshot inset (1917 police photo) bottom-right as a "file" prop
doc=Image.new("RGB",(330,300),(226,210,178))
dn=Image.effect_noise((330,300),25).convert("L")
doc=Image.composite(Image.new("RGB",(330,300),(200,182,148)),doc,dn.point(lambda v:int(v*0.5)))
dd=ImageDraw.Draw(doc)
mono=ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf",24)
hand=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",30)
dd.text((20,18),"LAUNDRY BOOK 1860",font=mono,fill=(60,40,30))
dd.line((20,52,310,52),fill=(90,60,40),width=2)
for i,(t,n) in enumerate([("Miss C. Kent:",""),("  Nightdress","1"),("",""),("","")]):
    yy=64+i*34; dd.text((24,yy),t,font=hand,fill=(50,35,25)); dd.text((270,yy),n,font=hand,fill=(50,35,25))
dd.ellipse((258,94,300,136),outline=(170,25,25),width=4)
st=Image.new("RGBA",(300,90),(0,0,0,0));sd=ImageDraw.Draw(st)
sd.rounded_rectangle((4,4,296,86),10,outline=(170,25,25,230),width=6)
sd.text((150,46),"MISSING",font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",56),fill=(170,25,25,230),anchor="mm")
st=st.rotate(-6,expand=True,resample=Image.BICUBIC)
doc=doc.convert("RGBA");doc.alpha_composite(st,(14,205))
doc=doc.rotate(4,expand=True,resample=Image.BICUBIC)
sh=Image.new("RGBA",doc.size,(0,0,0,0));sh.putalpha(doc.split()[3].point(lambda v:int(v*0.6)));sh=sh.filter(ImageFilter.GaussianBlur(10))
bg=bg.convert("RGBA");bg.alpha_composite(sh,(955,425));bg.alpha_composite(doc,(945,415))
# headline text with red brush bars
d=ImageDraw.Draw(bg)
FONT="/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
CREAM=(246,232,200)
lines=[("THE DETECTIVE",False,78),("WAS RIGHT.",True,124),("IT RUINED",False,112),("HIM.",True,170)]
y=48
def brush(x0,y0,x1,y1):
    layer=Image.new("RGBA",(W,H),(0,0,0,0));ld=ImageDraw.Draw(layer)
    for i in range(14):
        jy=random.randint(-6,6);jx=random.randint(-14,14)
        ld.polygon([(x0+jx-10,y0+8+jy),(x1+jx+16,y0+jy),(x1+jx+4,y1+jy),(x0+jx-18,y1+6+jy)],fill=(178,18,20,60))
    ld.polygon([(x0,y0+10),(x1,y0+4),(x1-8,y1-4),(x0-6,y1)],fill=(186,20,22,235))
    return layer.filter(ImageFilter.GaussianBlur(1.2))
for text,red,size in lines:
    f=ImageFont.truetype(FONT,size)
    tw=d.textlength(text,font=f); bb=f.getbbox(text)
    x=int(330-tw/2)+15
    if red:
        bg.alpha_composite(brush(x-28,y+bb[1]-8,x+tw+28,y+bb[3]+10))
        d=ImageDraw.Draw(bg)
    for dx,dy in [(5,6),(3,4)]:
        d.text((x+dx,y+dy),text,font=f,fill=(0,0,0,200))
    d.text((x,y),text,font=f,fill=CREAM)
    y+=int(size*1.02)+ (14 if red else 4)
# red underline swoosh
bg.alpha_composite(brush(60,y+6,560,y+20))
out=bg.convert("RGB")
out=ImageEnhance.Contrast(out).enhance(1.06)
out.save("/home/user/Youtube/out/thumbnail.jpg",quality=92)
print(y)
