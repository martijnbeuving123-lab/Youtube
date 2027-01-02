"""Graham cut out of the FBI photograph along a hand-drawn outline (the photo itself is not changed)."""
from PIL import Image,ImageDraw,ImageFilter
HEAD=[(520,4),(560,8),(610,24),(645,52),(668,90),(681,140),(679,185),(676,205),(676,240),(668,268),(652,288),(640,292),(634,330),(622,372),(630,402),(640,418)]
RIGHT=[(700,444),(760,470),(840,500),(868,540),(895,590),(912,650),(924,720),(945,800),(968,870),(990,930),(996,1000),(985,1060),(960,1120),(945,1200),(930,1275)]
LEFT=[(120,1275),(112,1100),(108,960),(112,820),(122,700),(140,600),(175,535),(240,495),(330,458),(400,425),(440,400),(436,385),(420,345),(412,303),(395,300),(376,275),(366,235),(364,212),(375,203),(394,208),(398,212),(392,185),(380,150),(379,105),(392,65),(420,35),(460,14)]
def graham(bottom=1275):
    g=Image.open('/home/user/Youtube/videos/graham/assets/img/fbi_graham.jpg').convert('L').crop((500,0,2100,1700))
    s=4/3; m=Image.new('L',(g.width*2,g.height*2),0)
    ImageDraw.Draw(m).polygon([(x*s*2,y*s*2) for x,y in HEAD+RIGHT+LEFT],fill=255)
    m=m.resize(g.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.8))
    return g.crop((0,0,g.width,int(bottom*s))),m.crop((0,0,g.width,int(bottom*s)))
