"""Every still picture of the film: real FBI photographs and drawings, whole and in their own colours, pinned to black paper; real places; a few lines of text.
Writes assets/img/c_<name>.jpg (+ .bg.jpg/.fg.png for tools/motion.py render_print) and the credits. ~/kvenv/bin/python plates.py [--sheet]"""
import os,sys,json,re,math
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
V=os.path.dirname(os.path.abspath(__file__)); I=V+'/assets/img/'; sys.path.insert(0,V); sys.path.insert(0,V+'/../../tools'); import chalk,credits as cr
from chalk import F,WH,RED,YEL,GR
W,H=1920,1080; BW,BH=2112,1188
def bgp(c=(1,1,1),lift=1.35):
    b=cv2.resize(chalk.PAPER,(BW,BH))*lift*np.array(c,np.float32); y,x=np.mgrid[0:BH,0:BW]; b=b+26*np.exp(-(((x-BW/2)/900)**2+((y-BH/2)/560)**2))[...,None]; return Image.fromarray(np.clip(b,0,255).astype(np.uint8))
def paper(im,h,a=0,border=14,pin=True,col=(246,243,234)):
    im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS); f=Image.new('RGB',(im.width+2*border,h+2*border),col); f.paste(im,(border,border)); f=f.convert('RGBA')
    if pin: d=ImageDraw.Draw(f); x=f.width//2; d.ellipse((x-15,6,x+15,36),fill=(206,44,38,255)); d.ellipse((x-9,10,x+1,20),fill=(255,176,164,255))
    return f.rotate(a,Image.BICUBIC,expand=True)
def lay(name,items,bg=None,text=()):
    """items: (rgba, cx, cy) on a 1920x1080 stage"""
    bg=bg or bgp(); fg=Image.new('RGBA',(BW,BH),(0,0,0,0)); ox,oy=(BW-W)//2,(BH-H)//2
    for p,cx,cy in items:
        sh=Image.new('L',(BW,BH),0); sh.paste(p.getchannel('A').point(lambda v:int(v*.62)),(int(cx-p.width/2+ox+14),int(cy-p.height/2+oy+22))); k=Image.new('RGBA',(BW,BH),(0,0,0,255)); k.putalpha(sh.filter(ImageFilter.GaussianBlur(20))); fg=Image.alpha_composite(fg,k)
        t=Image.new('RGBA',(BW,BH),(0,0,0,0)); t.paste(p,(int(cx-p.width/2+ox),int(cy-p.height/2+oy))); fg=Image.alpha_composite(fg,t)
    d=ImageDraw.Draw(fg)
    for x,y,s,size,c,anc in text: d.text((x+ox,y+oy),s,font=F(size),fill=c,anchor=anc)
    bg.save(I+f'c_{name}.bg.jpg',quality=92); fg.save(I+f'c_{name}.fg.png'); o=bg.convert('RGBA'); o.alpha_composite(fg); o.convert('RGB').crop((ox,oy,ox+W,oy+H)).save(I+f'c_{name}.jpg',quality=90); OUT.append(name)
def full(name,im,cx=.5,cy=.5,z=1.0,dark=1.0,tint=(1,1,1)):
    im=im.convert('RGB'); s=max(BW/im.width,BH/im.height)*z; ww,hh=BW/s,BH/s; x=min(max(cx*im.width-ww/2,0),im.width-ww); y=min(max(cy*im.height-hh/2,0),im.height-hh); im=im.resize((BW,BH),Image.LANCZOS,box=(x,y,x+ww,y+hh))
    if dark!=1 or tint!=(1,1,1): im=Image.fromarray(np.clip(np.asarray(im).astype(np.float32)*dark*np.array(tint,np.float32),0,255).astype(np.uint8))
    im.save(I+f'c_{name}.jpg',quality=92); [os.path.exists(I+f'c_{name}.{e}') and os.remove(I+f'c_{name}.{e}') for e in ('bg.jpg','fg.png')]; OUT.append(name)
OUT=[]; op=lambda n: Image.open(I+n+'.jpg').convert('RGB')
CO=op('samuel-little-booking-photos-composite-100619'); TL=op('samuel-little-booking-photo-timeline-100619'); k=CO.width/1500; j=TL.width/1800
M={n:CO.crop([int(v*k) for v in b]) for n,b in dict(m73=(128,4,402,330),m68=(690,2,878,220),m67=(1072,4,1248,250),m72=(1266,4,1496,242),m77=(1240,256,1496,636),m78=(192,320,538,594),m85=(3,340,187,690),m75=(243,614,424,856),m95=(1030,636,1300,1000),m94=(640,300,962,707),m88=(1318,652,1497,1000),m93=(470,724,686,1000)).items()}
M.update({n:TL.crop([int(v*j) for v in b]) for n,b in dict(t84=(939,60,1092,208),t90=(1279,486,1428,632),t74=(495,60,634,208)).items()})
def photos():
    for n,h in dict(m73=900,m68=900,m67=900,m72=900,m77=940,m85=940,m75=900,m95=900,m94=960,t84=900,m88=920,t90=900,m78=780,t74=820).items():
        lay(n,[(paper(M[n],h,{'m73':-1.5,'m68':2,'m67':-2,'m72':1.5,'m77':-1.5,'m85':1.2,'m75':2,'m95':-1,'m94':1,'t84':-1.2,'m88':1.5,'t90':-1}.get(n,1.5)),960,540)])
    for n,c,z in (('m73',(.5,.36),1),('m77',(.5,.28),1),('m75',(.56,.34),1),('m94',(.5,.4),1),('m95',(.5,.3),1),('m85',(.5,.35),1),('t84',(.5,.42),1),('m72',(.5,.45),1)): full('f'+n,M[n],*c,z)
    lay('trio',[(paper(M['m68'],640,-3),380,540),(paper(M['m67'],640,1.5),960,560),(paper(M['m73'],640,3),1545,530)])
    lay('five',[(paper(M[a],430,r),x,y) for a,r,x,y in (('m68',-3,260,290),('m72',2,760,270),('m73',-1,1270,290),('m75',2.5,1690,300),('m77',-2,420,800),('m78',1.5,1000,800),('t84',-2,1540,800))])
    full('album',CO,.5,.5,1.0); full('album_l',CO,.2,.35,1.9); full('album_r',CO,.85,.4,1.9); lay('timeline',[(paper(TL,690,0,10),960,540)])
def drawings():
    D=[f[:-4] for f in sorted(os.listdir(I)) if re.match(r'w_\w+\.jpg$',f)]
    for n in D:
        im=op(n); lay(n[2:]+'_p',[(paper(im,1000,(-1.4 if len(n)%2 else 1.4),12),960,545)]); full(n[2:]+'_z',im,.5,.475,1.0)
    full('mary_ann_z',op('w_mary_ann'),.5,.42,1.1); full('little_woods_z',op('w_little_woods'),.42,.47,1.0); full('little_woods_t',op('w_little_woods'),.18,.14,1.7)
    def wall(name,ns,cols,h):
        rows=math.ceil(len(ns)/cols); it=[]
        for q,n in enumerate(ns): it.append((paper((lambda a:a.crop((0,0,a.width,int(a.height*.80))) if n=='mary_ann' else a)(op('w_'+n)),h,[-2,1.3,-.8,2,-1.6,.9][q%6],8),1920*((q%cols)+.5)/cols,1080*((q//cols)+.5)/rows))
        lay(name,it)
    wall('wall_a',['mary_ann','monroe','savannah84','covington','plant_city','la96w','atlanta84','ruth'],4,500); wall('wall_b',['homestead','houston','jo','kendall','fort_myers','new_orleans_w','charleston','maryland'],4,500); wall('wall_c',['atlanta81','cincinnati','las_vegas','la87','la92','miami71'],3,510)
    wall('wall_all',[n[2:] for n in D if not re.search('tampa|pascagoula|west_memphis|sheila',n)][:24],8,330); wall('duo1',['west_memphis','pascagoula'],2,960); wall('trio_w',['phoenix','homestead','savannah74'],3,900)
def places():
    c=cr.load(V); h=lambda n: n in c and os.path.exists(I+n+'.jpg')
    P=dict(sd94a=('sd94a',.5,.5,1,.72),sd94b=('sd94b',.5,.5,1,.72),sd94c=('sd94c',.5,.5,1,.72),sd94sign=('sd94sign',.5,.45,1.1,.55),sd94e=('sd94e',.5,.5,1,.72),gautier=('gautier_cem',.5,.55,1,.95),gautier2=('gautier_cem',.35,.6,1.7,.95),depot=('pas_depot',.5,.5,1,1),passign=('pas_sign',.5,.5,1,1),pasbridge=('pas_bridge',.5,.5,1,1.1),ingalls=('ingalls',.5,.5,1,1),sunset=('sunset_a',.5,.5,1,1),sunset2=('sunset_b',.5,.5,1,1),lw1=('lw1',.5,.5,1,1),lw2=('lw2',.5,.5,1,1),court=('court_la',.5,.42,1,1),court2=('court_la',.5,.3,1.7,1),fbi=('fbi1',.5,.5,1,1),fbi2=('fbi2',.5,.5,1,1),wise=('wise',.5,.5,1,1),river=('missriver',.5,.5,1,1),river2=('missriver2',.5,.5,1,1),la1=('la1',.5,.5,1,.95),la2=('la2',.5,.5,1,.95),la3=('la3',.5,.5,1,.95),harbor=('harbor',.5,.5,1,.9),sdmarket=('sdmarket',.5,.5,1,.55))
    for n,(s,x,y,z,d) in P.items():
        if h(s): full(n,op(s),x,y,z,d,(1,1,1) if d>.8 else (.80,.92,1.22))
    if h('birdlong_recon'): im=op('birdlong_recon'); lay('recon',[(paper(im,min(960,int(1500*im.height/im.width)),1),960,540)]); lay('clara',[(paper(im,min(800,int(780*im.height/im.width)),-2),530,540),(paper(op('w_pascagoula'),960,1.5),1390,540)])
def texts():
    def q(name,rows,who,c=WH):
        size=min(150,int(1560/max(ImageFont.truetype(chalk.R+'/tools/fonts/Anton-Regular.ttf',100).getlength(r.strip('*')) for r in rows)*100)); y=540-(len(rows)*size*1.25+90)/2+size*.6; b=bgp(); d=ImageDraw.Draw(b); ox,oy=(BW-W)//2,(BH-H)//2
        for r in rows: m=Image.new('L',(BW,BH),0); ImageDraw.Draw(m).text((960+ox,y+oy),r.strip('*'),font=F(size),fill=255,anchor='mm'); g=np.clip(cv2.resize(chalk.GRAIN,(BW,BH))+.25,0,1); b.paste(Image.new('RGB',b.size,YEL if r[0]=='*' else c),(0,0),Image.fromarray((np.asarray(m)*g).astype(np.uint8))); y+=size*1.25
        d=ImageDraw.Draw(b); d.text((960+ox,y+oy+20),who,font=F(44,'s'),fill=(190,188,180),anchor='mm'); b.save(I+f'c_{name}.jpg',quality=92); OUT.append(name)
    q('t_believe',['I WASN\'T TELLING THE TRUTH,','ACCORDING TO THE JURY.','*THEY DIDN\'T BELIEVE ME.'],'Laurie Barros, to the BBC'); q('t_care',['I DIDN\'T THINK ANYBODY','WOULD *CARE*'.replace('*',''),'*OR BELIEVE ME.'],'Leila McClain, in court, 2014'); q('t_hood',['I\'M NOT GOING TO GO OVER','IN THE WHITE NEIGHBORHOOD'],'Samuel Little, police recording'); q('t_afraid',['I\'M DOING IT AFRAID.','*I\'M DOING IT ANYWAY.'],'Laurie Barros, to the BBC')
    q('t_three',['SUNSET HILLS, 1976','*3 MONTHS'],'county jail'); q('t_four',['SAN DIEGO','*4 YEARS'],'he served about two and a half'); [q('n_'+n,[a],b) for n,a,b in (('mindy','MELINDA LaPREE','22'),('mount','PATRICIA ANN MOUNT','26'),('alford','CAROL ALFORD','41'),('nelson','AUDREY NELSON','35'),('apodaca','GUADALUPE APODACA','46'),('brothers','DENISE BROTHERS','Odessa, Texas, 1994'),('zena','ZENA MARIE JONES','30'),('hilda','HILDA NELSON','she lived'),('leila','LEILA McCLAIN','she lived'),('leila2','LEILA McCLAIN','1959 - 2018'),('tonya','TONYA JACKSON','she lived'),('laurie','LAURIE BARROS','she lived'))]; q('t_names',['CAROL ALFORD  ·  AUDREY NELSON','GUADALUPE APODACA  ·  DENISE BROTHERS','MELINDA LaPREE  ·  PATRICIA MOUNT','CLARA BIRDLONG  ·  ZENA JONES'],'')
def creds():
    global OUT; OUT=[f[2:-4] for f in os.listdir(I) if re.match(r'c_\w+\.jpg$',f) and not re.search(r'_r\d\.jpg$',f)]; c=cr.load(V); U='https://www.fbi.gov/news/stories/samuel-little-most-prolific-serial-killer-in-us-history-100619'
    for n in OUT:
        if n in ('album','album_l','album_r','timeline','trio','five') or re.match(r'f?[mt]\d\d$',n): c['c_'+n]=dict(title='Booking photographs of Samuel Little, 1966-1995',page=U,license='Public domain (U.S. government publication)',artist='',credit='FBI',kind='case')
        elif re.search(r'_(p|z|t)$',n) or n.startswith(('wall','duo','trio_w')): c['c_'+n]=dict(title='Drawing by Samuel Little, published by the FBI to identify his victims',page=U,license='Public domain (U.S. government publication)',artist='Samuel Little',credit='FBI',kind='case')
    SRC=dict(gautier='gautier_cem',gautier2='gautier_cem',depot='pas_depot',passign='pas_sign',pasbridge='pas_bridge',sunset='sunset_a',sunset2='sunset_b',court='court_la',court2='court_la',fbi='fbi1',river='missriver',river2='missriver2',recon='birdlong_recon',clara='birdlong_recon')
    for n in OUT:
        s=SRC.get(n,n)
        if 'c_'+n not in c and s in c: c['c_'+n]=dict(c[s])
    for n in OUT:
        if n.startswith(('t_','n_')): c['c_'+n]=dict(title='Our own typography',page='',license='own work',artist='Precinct Archive',credit='own work',kind='case')
    cr.save(V,c)
if __name__=='__main__':
    G=sys.argv[2:] or ['photos','drawings','places','texts']; [globals()[g]() for g in G if g!='creds']; creds(); print(len(OUT),'plates')
    import subprocess
    for q in range(0,len(OUT),42): subprocess.run(['montage',*[I+f'c_{n}.jpg' for n in OUT[q:q+42]],'-resize','300x169','-geometry','+3+3','-tile','7x',sys.argv[1]+f'/pl{q//42}.jpg'])
