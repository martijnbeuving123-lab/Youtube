"""Plates: every photograph cropped to 16:9 and graded for its time of day. name: (source, x0,y0,width fraction, grade)."""
import os,sys,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as T
I=os.path.dirname(os.path.abspath(__file__))+'/assets/img/'; W,H=2112,1188
G=dict(eve=((14,20,34),(86,104,128),(232,232,222),.95),night=((4,8,20),(30,46,78),(150,172,200),1.35),warm=((34,20,12),(146,108,76),(255,240,212),.95),bw=((14,15,18),(122,124,126),(246,245,240),1.0),cold=((16,22,28),(112,126,134),(240,244,242),1.0),lamp=((20,14,10),(120,92,66),(250,226,186),1.15))
P=dict(
 weigh=('weigh1',.16,.14,.80,'eve'),case=('weigh1',.24,.16,.46,'eve'),case2=('weigh1',.30,.22,.30,'eve'),chutecase=('weigh1',.36,.50,.44,'eve'),counter_a=('counter1',.08,.10,.84,'eve'),counter_b=('counter1',.50,.12,.44,'eve'),counter_c=('counter3',.08,.10,.84,'eve'),counter_d=('counter3',.20,.40,.50,'eve'),
 bagroom=('bagroom',.06,.14,.88,'eve'),chute=('bagchute',.40,.10,.55,'eve'),tags=('bagtags',.10,.22,.84,'eve'),tags2=('bagtags',.14,.40,.34,'eve'),receive=('bagreceive',.05,.36,.60,'eve'),
 hall=('waitroom',.05,.10,.90,'night'),hall2=('lobby',.05,.12,.90,'night'),stand=('newsstand',.06,.16,.88,'eve'),entrance=('entrance2',.05,.12,.90,'night'),entrance_d=('entrance',.05,.10,.90,'night'),
 plane=('boarding3',.05,.16,.90,'night'),nose=('signal2',.06,.20,.88,'night'),prop=('signal',.05,.10,.90,'night'),taxi=('taxi',.06,.30,.88,'night'),field=('field1',.05,.20,.88,'night'),fuel=('fuel',.06,.16,.86,'night'),load=('bagload',.06,.20,.86,'night'),
 cafe=('cafe2',.05,.14,.90,'eve'),cafe_b=('cafe4',.05,.14,.90,'eve'),cafe_c=('cafe1',.06,.24,.88,'eve'),cafe_d=('cafe4',.24,.34,.50,'eve'),
 supper=('supper1',.06,.18,.88,'lamp'),supper_b=('supper2',.06,.16,.88,'lamp'),beetnight=('beet3',.06,.24,.88,'night'),beet=('beet3',.06,.24,.88,'cold'),beetrows=('beet1',.06,.14,.88,'night'),ranch=('ranch',.06,.10,.90,'cold'),ranchnight=('ranch',.06,.10,.90,'night'),beet5=('beet5',.06,.24,.88,'cold'),
 crashfield=('fbi_field',.02,.06,.96,'bw'),crashtail=('fbi_field',.56,.58,.43,'bw'),tail=('fbi_tail',.02,.05,.96,'bw'),tail_n=('fbi_tail',.10,.02,.96,'night'),tailnum=('fbi_tail',.48,.05,.34,'bw'),wreck=('fbi_warehouse',.02,.10,.96,'bw'),wreck_b=('fbi_warehouse',.02,.52,.55,'bw'),wreck_c=('fbi_warehouse',.52,.24,.46,'bw'),
 face=('fbi_graham',.28,.0,.50,'bw'),man=('fbi_graham',.0,.0,.999,'bw'),eyes=('fbi_graham',.36,.028,.24,'bw'),hands=('fbi_graham',.14,.36,.72,'bw'),
 half=('fbi_graham',.17,.02,.34,'bw'),mouth=('fbi_graham',.41,.085,.19,'bw'),face_l=('fbi_graham',.28,.0,.50,'lamp'),eyes_l=('fbi_graham',.36,.028,.24,'lamp'),mouth_l=('fbi_graham',.41,.085,.19,'lamp'),man_l=('fbi_graham',.0,.0,.999,'lamp'),half_l=('fbi_graham',.17,.02,.34,'lamp'),face_c=('fbi_graham',.28,.0,.50,'cold'),range_n=('range1',.05,.10,.90,'night'),
 cust=('custcorner',.0,.10,.999,'night'),custdoor=('custdoor',.0,.20,.999,'night'),custsign=('custsign',.0,.0,.999,'night'),corridor=('custhall',.0,.14,.999,'lamp'),lift=('custlift',.0,.10,.999,'lamp'),lobby=('custlobby',.0,.14,.999,'lamp'),clockwall=('custclock',.06,.05,.88,'lamp'),
 typer=('typer',.05,.16,.90,'lamp'),typist=('typist',.10,.12,.84,'lamp'),steno=('steno',.06,.12,.88,'lamp'),secret=('secret',.06,.14,.88,'lamp'),denver=('denver',.05,.14,.90,'cold'),snow=('snow1',.05,.12,.90,'cold'),snow_n=('snow2',.05,.12,.90,'night'),range=('range1',.05,.10,.90,'warm'),
 court=('courtroom',.06,.18,.88,'cold'),jurors=('jury',.06,.28,.88,'cold'),jurybox=('jurybox',.05,.14,.90,'cold'),jurybox_b=('jurybox2',.05,.14,.90,'cold'),judge=('judge',.06,.24,.88,'cold'),
 trial=('court_still',.02,.21,.95,'bw'),trial_b=('court_still',.30,.24,.56,'bw'),
 drive=('drive50',.02,.10,.96,'warm'),beettruck=('beettruck',.06,.30,.88,'cold'),dicta=('dicta',.06,.14,.88,'eve'),colonnade=('colonnade',.05,.30,.90,'night'),supperhands=('supper2',.10,.44,.50,'lamp'))
def go(n):
    s,x,y,w,g=P[n]; im=cv2.imread(I+s+'.jpg',0); h,wd=im.shape; cw=int(w*wd); ch=int(cw*H/W); x0=min(int(x*wd),wd-cw); y0=max(0,min(int(y*h),h-ch))
    if ch>h: return n,'too flat'
    c=im[y0:y0+ch,x0:x0+cw].astype(np.float32); lo,hi=np.percentile(c,(.5,99.5)); c=np.clip((c-lo)/(hi-lo),0,1)
    c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_CUBIC); c=np.clip(c,0,1)
    if c.mean()>.62: c=c**1.35
    a,b,d,gm=G[g]; c=c**gm; a,b,d=(np.array(v,np.float32) for v in (a,b,d)); t=c[...,None]; o=np.where(t<.5,a+(b-a)*t*2,b+(d-b)*(t-.5)*2)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.30*np.clip(((xx/W-.5)/.5)**2+((yy/H-.5)/.5)**2-.35,0,1.4)[...,None]; o*=v
    cv2.imwrite(I+'c_'+n+'.jpg',o[...,::-1].clip(0,255).astype(np.uint8),[1,93]); return n,'ok'
if __name__=='__main__':
    with T(2) as e:
        for r in e.map(go,sys.argv[1:] or list(P)):
            if r[1]!='ok': print(*r)
