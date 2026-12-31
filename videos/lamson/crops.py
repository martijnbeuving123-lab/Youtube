"""Crops the plates out of the downloaded page scans. Coordinates are read from contact sheets (cells 400x540, thumbs 395x520). Run from repo root."""
import glob, os, sys, json
from PIL import Image
SRC="/tmp/ia/pg/"; OUT="videos/lamson/assets/img/"
fs=sorted(glob.glob(SRC+"*.jpg"))
P=[ # name, sheet index in fs, x0,y0,x1,y1 (sheet coordinates), rotate
("bailey_van","sims_118",70,65,292,172),("bailey_trial","sims_119",436,64,706,462,"r"),("witnesses","sims_122",908,66,1121,244),("amen","sims_123",1310,182,1446,318),("bailey_out","sims_124",1680,280,1892,400),
("midnight","sims_138",52,740,326,900),("coffee","sims_140",464,700,725,884),("embankment","sims_141",922,846,1108,1008),("court_cross","sims_146",1254,624,1512,1000,"r"),("xmas_ward","sims_163",1668,632,1882,752),
("xmas_van","sims_165",36,1145,256,1262),("xmas_pudding","sims_167",442,1148,714,1302),("river_night","0101sims_17.",879,1428,1081,1563),("station","sims_208",1728,1436,1880,1540),
("bank","0101sims_23.",90,310,287,444),("corridor","sims_246",458,84,542,150),("cell","sims_246",588,372,718,466),("ambulance","sims_322",1242,70,1398,168),("coroner","sims_324",1724,220,1918,324),
("inquest","sims_326",42,622,324,994,"r"),("oxford","sims_374",1252,648,1508,774),("cheapside","sims_378",1710,870,1910,1014),("strand","sims_380",98,1272,262,1392),("bond","0101sims_53.",486,1302,634,1390),
("board","0101sims_98.",868,1152,1098,1288),("royal_ex","0202sims_132",1264,1152,1502,1308),("yard","0202sims_14.",109,76,231,172),("policecourt","0202sims_153",856,190,1125,345),("museum","0202sims_17.",1324,112,1508,214),
("barts","0202sims_176",1674,82,1886,203),("kidward","0202sims_180",860,650,1094,764),("lightcure","0202sims_181",1304,664,1472,768),("tape","0202sims_213",62,1154,298,1274),("press","0202sims_216",445,1150,708,1320),
("papers","0202sims_216",445,1360,708,1550),("lobby","0202sims_247",857,1160,1106,1316),("cab","0202sims_248",1317,1420,1516,1540),("lounge","0202sims_253",98,322,258,440),("pawn_man","0202sims_49.",838,250,1112,410),
("pawn","0202sims_49.",838,100,1112,254),("pawnware","0202sims_51.",1234,74,1402,200),("sorting","0202sims_92.",1639,286,1903,476),
("mathews","msiala_100",434,640,660,960),("williams","msiala_134",830,648,1058,970),("hawkins","msiala_164",1248,670,1443,937),("lamson","msiala_5.",1647,674,1870,944),("poland","msiala_52",54,1206,248,1497)]
idx={os.path.basename(f):i for i,f in enumerate(fs)}
for p in P:
    n,key,x0,y0,x1,y1=p[:6]; f=[f for f in fs if key in f]; assert len(f)==1,(n,f); f=f[0]; k=fs.index(f)%15
    im=Image.open(f).convert("RGB"); s=min(395/im.width,520/im.height); ox,oy=k%5*400,k//5*540+16
    c=im.crop([int((v-o)/s) for v,o in ((x0,ox),(y0,oy),(x1,ox),(y1,oy))])
    if len(p)>6: c=c.rotate(-90,expand=True)
    c.save(OUT+n+".jpg",quality=93)
print(len(P))
