"""Upright pictures for the Short, in the same cut paper as the film. Nothing important above y = 560 (the hook stands there)."""
import paper as P, math, random, numpy as np
from paper import *
VW,VH=1080,1920
def sh_(c,seed=1):
    r=np.random.default_rng(seed); n=cv2.resize(r.standard_normal((80,45)).astype(np.float32),(VW,VH),interpolation=cv2.INTER_CUBIC)*6; yy,xx=np.mgrid[0:VH,0:VW].astype(np.float32); v=1-.32*np.clip(((xx/VW-.5)/.6)**2+((yy/VH-.55)/.6)**2-.25,0,1.2); return Image.fromarray(((np.ones((VH,VW,3),np.float32)*c+n[...,None])*v[...,None]).clip(0,255).astype(np.uint8)).convert('RGBA')
def ph(src,cx,dark=1.0,y0=0):
    im=cv2.imread(I+src+'.jpg'); h,w=im.shape[:2]; cw=int(h*VW/VH); x=int(min(max(cx*w-cw/2,0),w-cw)); im=cv2.resize(im[:,x:x+cw],(VW,VH),interpolation=cv2.INTER_CUBIC); return Image.fromarray((im[...,::-1]*dark).clip(0,255).astype(np.uint8)).convert('RGBA')
def put(bg,im,x,y,rot=0,sc=1):
    if sc!=1: im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
    X,Y=int(x-im.width/2),int(y-im.height/2); sx,sy=max(0,-X),max(0,-Y); w,h=min(im.width-sx,VW-max(0,X)),min(im.height-sy,VH-max(0,Y)); bg.alpha_composite(im.crop((sx,sy,sx+w,sy+h)),(max(0,X),max(0,Y))); return bg
def vglow(bg,x,y,r,c,a):
    n=np.asarray(bg.convert('RGB')).astype(np.float32); yy,xx=np.mgrid[0:VH,0:VW].astype(np.float32); g=np.exp(-(((xx-x)**2+(yy-y)**2)/(r*r)))[...,None]*a; return Image.fromarray((n+g*np.array(c)).clip(0,255).astype(np.uint8)).convert('RGBA')
def save(n,im): im.convert('RGB').save(I+'asis_'+n+'.jpg',quality=93)
R_=(196,60,46)
save('v_gift',put(sh_(R_),parcel(780,540),540,950,-5))
b=sh_(NAVY,2); a=man(165,CREAM); rr=man(165,RED)
for i in range(44): put(b,a if i!=16 else rr,72+(i%11)*94,690+(i//11)*178)
save('v_44',b)
bg_=bag(1150); save('v_scale',put(put(put(sh_(SKY,3),bg_,470,1000),Cut(1000,200).rect(0,0,1000,90,GREY,12).rect(150,90,850,200,INK).done(5),520,1650),label('37 LB OVER',120,YEL,INK,AN),700,1500,4))
save('v_bag',put(put(sh_(SKY,3),bg_,500,1120,0,1.05),label('?',330,YEL,INK,AN),850,1590,6))
import cutout; g,m=cutout.graham(1200); g=g.convert('RGBA'); g.putalpha(m); k=1250/g.height; g=g.resize((int(g.width*k),1250),Image.LANCZOS); e=g.getchannel('A').filter(ImageFilter.MaxFilter(15)); w_=Image.new('RGBA',g.size,WHITE+(255,)); w_.putalpha(e); w_.alpha_composite(g)
save('v_him',put(put(sh_((206,190,150),4),w_,500,1285),label("\"I'M SURE YOU WILL\"",96,YEL,INK,AN),540,1760,-2))
save('v_him2',put(sh_((150,164,178),4),w_,520,1330,0,1.0))
n=ph('c_ranchnight',.62,.9); n=vglow(n,540,1180,330,(255,176,84),1.25); n=vglow(n,540,1180,120,(255,236,190),1.2); n=vglow(n,800,900,40,(255,190,110),.9); save('v_fire',put(n,airliner(620).done(4),420,860,-24))
save('v_tail',ph('c_tail',.72)); save('v_wreck',ph('c_wreck',.62)); save('v_eyes',ph('c_eyes',.42)); save('v_face',ph('c_face',.35)); save('v_court',ph('c_jurors',.5)); save('v_corr',ph('c_corridor',.6)); save('v_plane',ph('c_plane',.5))
fr=Cut(860,680).poly([(40,90),(280,20),(570,70),(790,30),(845,290),(740,480),(790,620),(470,665),(280,590),(80,630),(14,400),(92,250)],RED).text(430,350,'HO',AN,400,(44,78,150)).done(7); save('v_ho',put(put(sh_(CREAM,5),fr,540,1120,-6),label('PART OF A BATTERY',86,INK,YEL,AN),540,1640,2))
x=ph('c_wreck_b',.5,.55); d=ImageDraw.Draw(x)
for i in range(0,760,44):
    for p,q in (((160+i,820),(160+i+24,820)),((160+i,1480),(160+i+24,1480))): d.line([p,q],fill=YEL,width=10)
for i in range(0,660,44):
    for X in (160,920): d.line([(X,820+i),(X,820+i+24)],fill=YEL,width=10)
save('v_empty',put(x,label('HER SUITCASE',110,YEL,INK,AN),540,1150,-2))
pc=parcel(640,520); X_=Cut(640,520).line([(30,30),(610,490)],INK,40).line([(610,30),(30,490)],INK,40).done(4)
for i,(t,c) in enumerate((('NEVER BOUGHT IT',1),('NEVER PACKED IT',1),('STOLEN GOODS',0))):
    b=put(sh_(R_),pc,540,930,-4); b=put(b,X_,540,930,-4) if c else b; save(f'v_st{i+1}',put(b,label(t,120,CREAM,INK,AN),540,1580,1))
save('v_gift2',put(put(sh_(R_),parcel(700,580),540,980,4),label('A CHRISTMAS PRESENT?',100,YEL,INK,AN),540,1520,-2))
pol=Cut(780,560).rect(0,0,780,560,CREAM,8).rect(0,0,780,100,NAVY,8).text(390,54,'AIR TRIP POLICY',AN,66,WHITE).text(390,260,'$37,500',AN,190,RED).text(390,430,'PAYABLE TO',BE,50,GREY).text(390,500,'JACK G. GRAHAM',MO,48).done(6); ch=Cut(980,420).rect(0,0,980,420,BROWN,10).rect(430,20,550,120,YEL,8).done(6); save('v_chest',put(put(sh_((64,46,34),6),pol,540,1000,-4),ch,540,1560))
gl=Cut(420,640).poly([(0,0),(420,0),(368,640),(52,640)],(206,224,232,130)).poly([(18,170),(402,170),(362,626),(58,626)],(150,190,210,200)).poly([(40,14),(84,14),(116,610),(86,610)],(255,255,255,130)).done(4); save('v_water',vglow(put(put(sh_((52,40,32),7),Cut(1200,420).rect(0,0,1200,420,(104,68,42)).done(0,.6),540,1760),gl,540,1260),540,700,420,(90,66,34),.9))
save('v_dyn',put(put(sh_((60,26,24),8),label('25 STICKS OF',130,CREAM,INK,AN),540,760,-2),label('DYNAMITE',250,YEL,INK,AN),540,1040,-3))
b=sh_(CREAM,9); a1=man(165,(206,196,176)); 
for i in range(44): put(b,a1 if i!=16 else man(200,RED),72+(i%11)*94,690+(i//11)*178)
save('v_one',b)
def page(nm,box,mark,lab):
    im=Image.open(I+'log_'+nm+'.jpg').convert('L'); k=im.width/1000; c=im.crop([int(v*k) for v in box]); c=c.resize((1000,int(1000*c.height/c.width)),Image.LANCZOS); a=np.asarray(c).astype(np.float32)[...,None]/255; a=np.array([30,32,40])+(np.array([243,236,222])-np.array([30,32,40]))*a; z=1000/(box[2]-box[0])
    for m in mark: x0,y0,x1,y1=[int((m[j]-box[j%2])*z) for j in range(4)]; a[max(0,y0-3):y1+3,max(0,x0-6):x1+6]*=np.array([1,.86,.3])
    q=Cut(1000,c.height+60).rect(0,0,1000,c.height+60,(243,236,222)); q.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'),0,30); return put(put(sh_((52,56,68),10),q.done(6),540,960,-2),(label(lab,72,YEL,INK,AN) if lab else Image.new('RGBA',(4,4),(0,0,0,0))),540,960-c.height/2-120,-2)
save('v_log',page('0117',(100,370,800,500),[(112,379,816,398),(270,399,352,418),(112,436,742,457)],''))
save('v_memo',page('memo',(360,222,920,306),[(366,264,912,284)],'FBI NOTE, THAT NIGHT'))
save('v_reason',page('0143',(112,318,620,440),[(236,322,620,342),(120,342,620,361)],'HIS WORDS, 1:33 A.M.'))
save('v_denied',page('0142',(100,830,660,890),[(225,840,660,860),(106,860,660,880)],'FBI NOTES, 1:33 A.M.'))
save('v_motive',page('0117',(100,666,830,780),[(112,711,850,732)],'FBI LOG, 1:33 A.M.'))
