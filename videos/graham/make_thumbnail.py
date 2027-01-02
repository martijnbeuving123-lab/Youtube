"""Thumbnail: a paper collage of real pictures. Graham (FBI photograph) + a heavy case (Library of Congress, Washington 1941, tag blanked) on a Colorado beet field (same source)."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from cutout import graham
W,H=1280,720; A='../../tools/fonts/Anton-Regular.ttf'
def tint(im,lo,mid,hi,cut=0.5): return ImageOps.colorize(ImageOps.autocontrast(im.convert('L'),cutoff=cut),lo,hi,mid)
BAG=[(-105,645),(-118,560),(-112,450),(-95,380),(-70,330),(-40,306),(0,301),(50,310),(100,325),(125,313),(150,280),(180,255),(215,247),(245,235),(300,200),(310,190),(380,130),(395,90),(440,20),(495,-20),(490,-60),(500,-100),(600,-100),(600,80),(540,130),(470,180),(385,265),(360,262),(345,300),(320,330),(306,345),(308,368),(350,362),(358,385),(420,408),(455,430),(478,490),(488,600),(470,720),(440,760),(400,785),(350,794),(310,785),(270,755),(200,722),(100,690),(0,665)]
HOLE=[(142,318),(165,300),(203,288),(212,328),(240,340),(248,350),(244,360),(200,352),(165,338)]
TAG=[(272,384),(350,363),(369,458),(293,491)]
def bag():
    w=Image.open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/assets/img/weigh1.jpg').convert('L'); k=.36*w.width/1000; X,Y=-200,-100
    c=w.crop((int(.36*w.width+X*k),int(.10*w.height+Y*k),int(.36*w.width+600*k),int(.10*w.height+820*k))); s=c.width/800
    P=lambda p:[((x-X)*s*2,(y-Y)*s*2) for x,y in p]
    m=Image.new('L',(c.width*2,c.height*2),0); d=ImageDraw.Draw(m); d.polygon(P(BAG),fill=255); d.polygon(P(HOLE),fill=0); m=m.resize(c.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))
    t=Image.new('L',(c.width*2,c.height*2),0); ImageDraw.Draw(t).polygon(P(TAG),fill=255); t=t.resize(c.size,Image.LANCZOS)
    c=ImageOps.autocontrast(c,cutoff=1).point(lambda v:min(255,int((v/255)**.72*255))); c.paste(246,(0,0),t)
    return tint(c,(38,20,10),(176,112,58),(255,244,226)),m
def sticker(bg,im,m,x,y,edge,blur=16):
    e=m.filter(ImageFilter.MaxFilter(edge)).point(lambda v:255 if v>90 else 0).filter(ImageFilter.GaussianBlur(1))
    sh=Image.new('RGBA',bg.size,(0,0,0,0)); k=Image.new('RGBA',im.size,(20,24,34,255)); k.putalpha(e.point(lambda v:int(v*.55))); sh.paste(k,(x+14,y+18),k)
    bg=Image.alpha_composite(bg,sh.filter(ImageFilter.GaussianBlur(blur))); bg.paste(Image.new('RGBA',im.size,(252,250,244,255)),(x,y),e); bg.paste(im,(x,y),m); return bg
def pad(im,m,n=20): 
    a=Image.new('RGB',(im.width+2*n,im.height+2*n)); a.paste(im,(n,n)); b=Image.new('L',a.size,0); b.paste(m,(n,n)); return a,b
if __name__=='__main__':
  f=Image.open('assets/img/beet3.jpg'); bg=ImageOps.fit(f.crop((int(.05*f.width),int(.08*f.height),int(.93*f.width),int(.66*f.height))),(W,H)); bg=tint(bg,(96,138,172),(168,202,222),(244,248,246)).convert('RGBA')
  for x in (612,500):                                                                      # the field without its workers
   pt=bg.crop((1150,470,1216,536)) if 0 else bg.crop((546,470,612,536)); mk=Image.new('L',pt.size,0); mk.paste(255,(7,7,59,59)); mk=mk.filter(ImageFilter.GaussianBlur(4)); bg.paste(pt,(x,470),mk)
  b,m=bag(); h=690; b=b.resize((int(b.width*h/b.height),h),Image.LANCZOS); m=m.resize(b.size,Image.LANCZOS); b,m=pad(b,m); bg=sticker(bg,b,m,600,-60,13)
  g,m=graham(900); g=tint(g,(22,20,26),(158,126,106),(255,248,238)); h=740; g=g.resize((int(g.width*h/g.height),h),Image.LANCZOS); m=m.resize(g.size,Image.LANCZOS); bg=sticker(bg,g,m,-235,-4,17)
  F=ImageFont.truetype(A,118); d=ImageDraw.Draw(bg); t="WHAT'S IN IT?"; tw=d.textlength(t,font=F); x,y=W-tw-62,562
  d.rectangle((x-26,y-4,x+tw+26,y+146),fill=(255,214,40)); d.text((x,y-8),t,font=F,fill=(18,18,22)); bg.convert('RGB').save('thumbs/c.jpg',quality=94); bg.convert('RGB').save('thumbnail.jpg',quality=94)
