"""Upright plates (1296x2304) for the Short: the picture stands in the lit doorway, under the question."""
import os,sys,zlib,numpy as np,cv2
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import look
W,H=1296,2304; look.W,look.H=W,H
def tall(n,src,t,box=(0,0,1,1),asp=.80,raw=False,pre='p_'):
    if raw: im=cv2.imread(look.I+src+'.jpg')[...,::-1].astype(np.float32)
    else: im=look.duo(np.clip(cv2.imread(look.I+pre+src+'.jpg',0).astype(np.float32)/255,0,1),'plain' if t in('night','plain') else t)
    h,w=im.shape[:2]; im=im[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]; h,w=im.shape[:2]
    if w/h>asp*1.02 and not raw: d=int((w-h*asp)/2); im=im[:,d:w-d]
    if w/h<asp*.98 and not raw: im=im[:int(w/asp)]
    pw=1130; im=cv2.resize(im,(pw,int(im.shape[0]*pw/im.shape[1])),interpolation=cv2.INTER_CUBIC if im.shape[1]<pw else cv2.INTER_AREA); ph=im.shape[0]
    if ph>1420: im=im[:1420]; ph=1420
    bg,_=look.wall(t,zlib.crc32(n.encode())%9999,W/2); y1=2010; y0=y1-ph if ph>900 else 1150-ph//2 if n[:2]=='t_' else 1330-ph//2; y1=y0+ph; x0=(W-pw)//2; yy=np.mgrid[0:H,0:W][0]; fl=H*.86; bg=np.where((yy>=fl)[...,None],bg/.55,bg); bg=np.where((yy>=y1)[...,None] if ph>900 else False,bg*.6,bg)
    if ph>900: sp=np.zeros((H,W),np.float32); cv2.fillPoly(sp,[np.array([(x0,y1),(x0+pw,y1),(W+200,H),(-200,H)])],1); bg=bg+np.array(look.LIGHT[t],np.float32)*(cv2.GaussianBlur(sp,(0,0),16)*.55)[...,None]
    f=24; fr=np.array(look.WALL[t],np.float32)*1.75+18; bg[y0-f:y1+(0 if ph>900 else f),x0-f:x0+pw+f]=fr if not raw else bg[y0-f:y1+(0 if ph>900 else f),x0-f:x0+pw+f]; bg[y0:y1,x0:x0+pw]=im
    cv2.imwrite(look.I+'asis_s_'+n+'.jpg',bg[...,::-1].clip(0,255).astype(np.uint8),[1,93])
L=[('door','hereiam','ward'),('here','hereiam_face','ward'),('face','closeup','plain',(.1,.02,.95,.7)),('trunkpic','police_trunk','sand',(.1,0,1,1)),('tag','tag1','night',(0,0,.62,1)),('ruth','after','sand',(0,0,1,.62)),('bnf','bnf','court',(.45,.1,1,.62)),('annesammy','anne_sammy','sand',(0,0,1,.75)),('anne','anne','sand'),('sammy','sammy','sand'),
 ('gallows','gallows','court'),('table','table','plain',(0,0,1,.75)),('jury','jury','court',(.25,0,.85,1)),('oval','judd_oval','court'),('hearing','hearing','ward'),('eyes','eyes','night',(.05,0,.95,1)),('ruth39','ruth39','ward',(0,0,1,.7)),('rope','rope','ward'),('cell','deathcell_ruth','night'),('stand','stand_face','court'),('rocker','rocker','plain',(0,0,.7,.8)),('hands','closeup_hands','court'),('moodc','mood_c','ward'),('smile','mood_smile','ward'),('lawyers','lawyers','plain',(.2,0,1,1)),('judd33','judd33','night'),('yard','yard_face','sand')]
R=[('t_here','t_hereiam','ward'),('t_bed','t_bed','ward'),('t_insane','t_insane','court'),('t_regain','t_regain','court'),('t_commute','t_commute','ward'),('t_induce','t_induce','ward'),('t_gum','t_gum','ward'),('t_back','t_imback','ward')]
def objs():
    import objects
    objects.W,objects.H=W,H
    for n,t,it in (('trunks','sand',[('trunk3',.60,.62,.62),('trunk',.46,.80,.84)]),('trunk','night',[('trunk',.5,.78,.92)])):
        bg,F,A=objects.scene('x',t,it,save=False); cv2.imwrite(look.I+f'asis_s_o_{n}.jpg',(bg*(1-A[...,None])+F)[...,::-1].clip(0,255).astype(np.uint8),[1,93])
def grab(card,t,n,q=.42):
    c=cv2.VideoCapture(D+f'/assets/cards/{card}.mp4'); c.set(0,t*1000); ok,im=c.read(); h,w=im.shape[:2]; im=im[:,int(w/2-h*q):int(w/2+h*q)]; cv2.imwrite(look.I+f'tmp_{n}.jpg',im)
    tall(n,f'tmp_{n}','plain' if 'box' in card else 'ward',raw=True); os.remove(look.I+f'tmp_{n}.jpg')
if __name__=='__main__':
    for a in L: tall(*a)
    for n,s,t in R: tall(n,s,t,(.03,.1,.97,.9),raw=True)
    objs(); [grab(*g) for g in [(f'n{i}',2.4,f'd{i}') for i in range(2,7)]+[('n1',.3,'doorshut'),('door_knock',3.14,'knock'),('n1',2.4,'dooropen'),('n7',2.4,'door7'),('key_ward',2.5,'key',.72),('box_open',3.6,'box')] if os.path.exists(D+f'/assets/cards/{g[0]}.mp4')]
