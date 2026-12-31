"""The intro: a door opens, and the name of the channel stands in its light."""
import numpy as np,cv2,drawn
from drawn import W,H,F,ease,wall,push
from PIL import Image,ImageDraw
bg=wall('ward',77); w0=np.array(drawn.look.WALL['ward'],np.float32); L=np.array(drawn.look.LIGHT['ward'],np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
f=F('b',250); g=F('b',62); A=Image.new('L',(W,H),0); d=ImageDraw.Draw(A); d.text((W/2,470),'PRECINCT ARCHIVE',font=f,fill=255,anchor='mm'); b=d.textbbox((W/2,470),'PRECINCT ARCHIVE',font=f,anchor='mm'); print(b); A=np.asarray(A).astype(np.float32)/255
B=Image.new('L',(W,H),0); ImageDraw.Draw(B).text((W/2,690),'THE TWO TRUNKS  ·  LOS ANGELES, 1931',font=g,fill=255,anchor='mm'); B=np.asarray(B).astype(np.float32)/255
def fr(s):
    k=ease((s-.1)/.7); half=20+k*1080; lit=np.clip((half-abs(xx-W/2))/90,0,1); im=bg*.55; im=im*(1-lit[...,None]*.86)+(L*(.80+.2*np.exp(-((xx-960)/900)**2-((yy-470)/420)**2)[...,None]))*lit[...,None]*.86
    im[int(H*.86):]*=.82
    ink=np.array((16,46,42),np.float32); a=(A*lit)[...,None]; im=im*(1-a)+ink*a; a=(B*lit*ease((s-.7)/.4))[...,None]; im=im*(1-a)+np.array((150,30,28),np.float32)*a
    y=600; ln=ease((s-.5)/.6)*(b[2]-b[0])/2; im[y:y+7,int(960-ln):int(960+ln)]=(214,160,20)
    return push(im,s,.05,5)
drawn.write('title',12,fr)
