"""Second crop step (P82/P93): everything to 16:9 (_w), faces to ~0.88 (_p), details from the real pictures. Run from repo root."""
import os
from PIL import Image
D="videos/lamson/assets/img/"
def cut(n,out,x0=0,y0=0,x1=1,y1=1,r=16/9,ay=.5):
    if not os.path.exists(D+n+".jpg"): print("missing",n); return
    im=Image.open(D+n+".jpg").convert("RGB"); w,h=im.size; im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))); w,h=im.size
    if w/h>r: a=int((w-h*r)/2); im=im.crop((a,0,w-a,h))
    else: hh=w/r; t=int((h-hh)*ay); im=im.crop((0,t,w,int(t+hh)))
    if im.width<1500: s=1500/im.width if r>1 else 1; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    im.save(D+out+".jpg",quality=93)
W="ambulance bailey_out bailey_trial bailey_van bank barts bell board bond cab cell cheapside coffee coroner corridor court_cross embankment inquest kidward lightcure lobby lounge midnight museum oxford papers paris1 paris2 pawn pawn_man pawnware policecourt press river_night royal_ex rx shanklin sorting station strand tape witnesses xmas_pudding xmas_van xmas_ward yard guys westminster landslip"
for n in W.split(): cut(n,n+"_w",ay={"bell":.25,"witnesses":.12,"inquest":.6,"cell":.2,"bailey_trial":.45,"coffee":.4}.get(n,.5))
cut("cartoon","cartoon_w",.02,.03,.98,.88,ay=.3)
for n,b in {"lamson":(.12,.05,.95,.80),"williams":(.05,.03,.98,.72),"mathews":(.05,.05,.98,.75),"hawkins":(0,.15,1,.95),"poland":(.05,0,.98,.65),"stevenson":(.06,.05,.98,.72)}.items(): cut(n,n+"_p",*b,r=.88,ay=0.1)
cut("lamson","lamson_face",.22,.08,.86,.55,r=.9,ay=.2); cut("lamson","lamson_w",0,.02,1,.60,ay=.35); cut("lamson","lamson_eye",.25,.16,.80,.42)
cut("williams","williams_face",.2,.06,.85,.5,r=.9,ay=.2); cut("mathews","mathews_face",.25,.08,.95,.55,r=.9,ay=.2); cut("poland","poland_face",.2,.02,.8,.42,r=.9,ay=.1)
cut("hawkins","hawkins_w",0,.2,1,.62); cut("stevenson","stevenson_w",.05,.10,.98,.50,ay=.3); cut("stevenson","stevenson_face",.28,.08,.85,.42,r=.9,ay=.1); cut("stevenson","stevenson_bench",.06,.28,.62,.50,ay=.6)
cut("aconite_col","aconite_w",.1,.08,.95,.42); cut("aconite_col","aconite_leaf",.05,.48,.98,.85); cut("aconite_plate","aconite_plate_w",.1,.05,.95,.4,ay=.6); cut("aconite_plate","aconite_root",.05,.6,.95,.95)
cut("poisons4","poisons_w",.1,.05,.95,.42); cut("chair","chair_w",.08,.53,.98,.83); cut("chair","chair_top",.08,.10,.98,.42)
cut("pharm","pharm_w",.1,.08,.95,.55,ay=.2); cut("rx2","rx2_w",.02,.03,.98,.42); cut("rx2","rx2_face",.3,.15,.95,.6,ay=.1); cut("syringe","syringe_w",.08,.18,.75,.42)
cut("oldbailey_18c","oldbailey_18c_w",.03,.25,.97,.75); cut("oldbailey_18c","oldbailey_18c_low",.03,.55,.97,.97)
cut("amen","amen_w",0,0,1,.7,ay=.1); cut("bailey_trial","trial_dock",.35,.35,1,1,ay=.6); cut("bailey_trial","trial_bench",0,0,.7,.6); cut("court_cross","cross_witness",.4,0,1,.6,ay=.4); cut("court_cross","cross_gallery",0,.4,.75,1)
cut("rx","rx_scales",.1,.2,.7,.75); cut("bell","bell_window",.55,.22,1,.72); cut("bell","bell_door",.28,.2,.72,.85,ay=.1); cut("inquest","inquest_men",.2,.4,1,.95); cut("pawn_man","pawn_face",.35,.1,.95,.8)
cut("river_night","river_lights",.4,.1,1,.8); cut("midnight","midnight_lamp",.45,0,1,.7); cut("station","station_board",.4,.1,1,.8); cut("xmas_pudding","xmas_table",.3,0,1,.85); cut("press","press_w2",0,0,.7,.7); cut("sorting","sorting_near",.3,.35,1,1)
cut("lightcure","lightcure_bench",.45,.1,1,.8); cut("museum","museum_case",.3,.2,1,1); cut("policecourt","policecourt_bench",.35,.2,1,.95); cut("coroner","coroner_man",.55,0,1,.75); cut("lounge","lounge_men",.4,.45,1,1); cut("strand","strand_cab",.4,.45,1,1)
