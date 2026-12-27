"""Crops the plates out of the page scans. LL coordinates are sheet coordinates (cells 400x540, thumbs 395x520): the cell is derived from them. Run from repo root."""
import glob, os
from PIL import Image, ImageFilter
OUT="videos/beck/assets/img/"
def ll(n,vol,leaf,x0,y0,x1,y1,rot=0):
    im=Image.open(f"/tmp/ia/big{vol}/f_{leaf:03d}.jpg").convert("RGB"); s=min(395/im.width,520/im.height); ox=int(x0//400*400); oy=int((y0-16)//540*540+16)
    c=im.crop([int((v-o)/s) for v,o in ((x0,ox),(y0,oy),(x1,ox),(y1,oy))])
    if rot: c=c.rotate(rot,expand=True)
    c.save(OUT+n+".jpg",quality=93)
L=[("river_night",1,17,79,350,281,482),("hansom_night",1,18,446,130,570,246),("late_early",1,18,595,303,712,460),("bank",1,23,892,312,1084,440),("bond",1,53,1286,222,1500,310),
("bankhall",1,75,137,830,320,958),("guard",1,76,452,725,596,858),("club",1,85,850,880,1044,1008),("smoking_club",1,87,1326,860,1508,996),
("station_pass",1,107,508,1380,716,1540),("bailey_van",1,118,874,1146,1088,1250),("ticket",1,118,994,1484,1112,1550),("bailey_trial",1,119,1238,1146,1504,1538,-90),("witnesses",1,122,1710,1148,1918,1324),
("judge",1,123,112,150,250,334),("bailey_out",1,124,480,282,690,398),("midnight",1,138,852,100,1130,434),("coffee",1,140,1264,160,1524,342),("embankment",1,141,1724,308,1904,466),
("court_cross",1,146,54,626,312,1000,-90),("station",1,208,864,900,1116,1015),("omnibus",1,209,1290,745,1470,870),("kingscross",1,209,1282,884,1486,1002),
("prison_corridor",1,246,855,1150,970,1270),("cell_writing",1,246,912,1400,1112,1545),("exercise",1,248,1252,1146,1498,1540,-90),("cell_sack",1,249,1652,1246,1760,1402),
("policeman",1,322,42,70,226,164),("coroner",1,324,560,190,718,322),("oxford",1,374,1254,90,1506,232),("cheapside",1,378,1706,322,1908,474),("strand",1,380,92,730,266,864),
("yard",2,14,510,74,628,172),("blackmuseum",2,17,922,68,1112,210),("sorting",2,92,1238,828,1502,1016),("tubes",2,96,1652,596,1914,782),("cable",2,96,1652,814,1914,1014),
("kxcorner",2,98,58,1146,306,1290),("hydepark",2,100,456,1444,712,1570),("tcr",2,103,854,1160,1080,1346),("hansom",2,109,1770,1148,1916,1246),
("fenchurch",2,125,60,72,306,216),("exchange",2,132,466,72,726,236),("cafe",2,144,1258,78,1508,238),("policecourt",2,153,54,620,324,1000),("hospital",2,176,474,622,684,770),
("tape",2,213,1258,612,1500,750),("press",2,216,1648,610,1904,782),("papers",2,216,1648,822,1904,1010),("subeditors",2,218,92,1252,314,1400),("lobby",2,247,1256,1158,1508,1312),
("arrival",2,248,1714,1366,1884,1558),("palmcourt",2,250,150,66,304,176),("smoking_grand",2,250,52,186,196,296),("writing_mail",2,250,152,322,302,462),("drawingroom",2,251,470,330,712,490),("lounge",2,253,886,320,1074,450),
("pawn",2,49,38,612,318,996),("pawnshop2",2,51,430,614,600,764),("museumcouple",2,68,1004,600,1104,772)]
for a in L: ll(*a)
def us(n,leaf,x0,y0,x1,y1):
    im=Image.open(f"/tmp/ia/us/x_{leaf:03d}.jpg").convert("L"); w,h=im.size; im.filter(ImageFilter.GaussianBlur(2.4)).crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))).filter(ImageFilter.UnsharpMask(5,90,0)).convert("RGB").save(OUT+n+".jpg",quality=95)
us("beck_full",7,.152,.165,.878,.848); us("smith81",28,.285,.275,.70,.695); us("ear_beck",66,.28,.092,.665,.415); us("ear_wyatt",66,.28,.52,.665,.835)
us("smith77",188,.20,.281,.742,.706); us("beck04_side",238,.116,.330,.482,.605); us("beck04",238,.482,.330,.822,.605)
us("wyatt04_side",254,.10,.140,.452,.430); us("wyatt04",254,.455,.140,.828,.430); us("wyatt_hat_side",254,.10,.536,.462,.822); us("wyatt_hat",254,.462,.536,.828,.822)
# second step (P82/P93): scenes to 16:9 (_w), details from the same pictures
D=OUT
def cut(n,out,x0=0,y0=0,x1=1,y1=1,r=16/9,ay=.5):
    im=Image.open(D+n+".jpg").convert("RGB"); w,h=im.size; im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h))); w,h=im.size
    if w/h>r: a=int((w-h*r)/2); im=im.crop((a,0,w-a,h))
    else: hh=w/r; t=int((h-hh)*ay); im=im.crop((0,t,w,int(t+hh)))
    if im.width<1500 and r>1: s=1500/im.width; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    im.save(D+out+".jpg",quality=93)
AY={"witnesses":.12,"judge":.18,"cell_sack":.25,"midnight":.8,"arrival":.35,"late_early":.1,"guard":.55,"policecourt":.12,"pawn":.75,"museumcouple":.05,"embankment":.4,"coffee":.4,"hospital":.5,"cell_writing":.8,"blackmuseum":.6,"coroner":.6,"station_pass":.2,"smoking_grand":.55}
for n in [a[0] for a in L]:
    if n not in("ticket",): cut(n,n+"_w",.02,.03,.98,.97,ay=AY.get(n,.5))
cut("cell_writing","cell_man",.42,.28,1,1,ay=.4); cut("bailey_trial","trial_dock",.35,.35,1,1,ay=.6); cut("bailey_trial","trial_bench",0,0,.7,.6); cut("court_cross","cross_witness",.4,0,1,.6,ay=.4); cut("court_cross","cross_gallery",0,.4,.75,1)
cut("lobby","lobby_hat",.42,.05,1,1,ay=.15); cut("exercise","exercise_near",.1,.4,.75,.9); cut("bailey_van","van_near",.55,.1,1,1); cut("prison_corridor","corridor_men",.1,.1,.75,.9,ay=.2); cut("midnight","midnight_lamp",.35,.35,1,.9)
cut("strand","strand_near",.35,.4,1,1); cut("cheapside","cheapside_near",0,.4,.7,1); cut("exchange","exchange_near",.15,.3,.75,1); cut("sorting","sorting_near",.3,.4,1,1); cut("subeditors","subeditors_near",.25,.3,1,1); cut("tcr","tcr_near",.1,.4,1,1)
cut("late_early","gent_hat",0,0,.62,.6,ay=.1); cut("arrival","arrival_man",.35,.3,1,.85); cut("museumcouple","couple_top",0,0,1,.5,ay=.1); cut("pawn","pawn_man",.25,.5,1,1,ay=.3); cut("policecourt","policecourt_bench",.3,.35,1,.75); cut("writing_mail","writing_near",.35,.35,1,1); cut("cafe","cafe_man",.45,.1,1,.95); cut("coroner","coroner_table",0,.35,1,1)
cut("bond","bond_cab",.0,.1,.6,1); cut("hansom","hansom_near",0,0,.75,1); cut("fenchurch","fenchurch_near",.05,.35,.7,1); cut("drawingroom","drawing_ladies",.15,.45,.95,1); cut("tubes","tubes_near",.05,.45,.8,1); cut("papers","papers_near",0,.45,.8,1); cut("tape","tape_man",0,.1,.6,.95); cut("omnibus","omnibus_near",.05,.1,.75,.95)
# faces
cut("beck_full","beck_top",.12,.02,.98,.44,r=.95,ay=.1); cut("beck_full","beck_face",.28,.02,.74,.25,r=.95,ay=.2); cut("beck_full","beck_hat_w",0,.0,1,.36,ay=.3)
cut("beck04","beck04_face",.1,.03,.9,.72,r=.9,ay=.1); cut("beck04","beck04_eyes",.08,.12,.92,.45); cut("wyatt04","wyatt04_face",.1,.08,.92,.75,r=.9,ay=.1); cut("wyatt04","wyatt04_eyes",.1,.15,.94,.48)
cut("smith81","smith81_face",.2,.1,.95,.55,r=.9,ay=.1); cut("smith81","smith81_no",0,0,1,.5,ay=.4); cut("smith77","smith77_face",.3,.05,.85,.5,r=.9,ay=.1); cut("smith77","smith77_w",.1,.05,1,.55,ay=.3); cut("wyatt_hat","wyatt_hat_face",.1,.2,.9,.85,r=.9)
