"""Doors stay open once open (the renderer loops a short card), a closed door that is knocked on, and a clear leak."""
import cv2,numpy as np,os,subprocess,math,drawn
C=drawn.D+'/assets/cards/' if hasattr(drawn,'D') else 'assets/cards/'
for n in ['n1','n2','n3','n4','n5','n6','n7','door_open','rope','votes','screen','torn','torn_r','box_open']:
    f=C+n+'.mp4'; d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    if d<12: subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f'tpad=stop_mode=clone:stop_duration={13-d:.2f}','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',C+'x.mp4'],check=True); os.replace(C+'x.mp4',f)
c=cv2.VideoCapture(C+'door_open.mp4'); ok,im=c.read(); im=im[...,::-1].astype(np.float32); cv2.imwrite('/tmp/w/door0.png',im[...,::-1])
def arcs(im,a):
    if a<=0: return im
    o=im.copy()
    for r in (70,120,170):
        for q in (-1,1): cv2.ellipse(o,(960,470),(r,r),0,-38 if q>0 else 142,38 if q>0 else 218,(255,214,60),11,cv2.LINE_AA)
    return im*(1-a)+o*a
KN=[3.1,3.52]
def fr(s): a=max([max(0,1-(s-k)/.36) for k in KN if s>=k] or [0]); sh=7*a*math.sin(s*90); return arcs(drawn.push(np.roll(im,int(sh),1),s,.09,8),a)
drawn.write('door_knock',9,fr); drawn.write('door_shut',12,lambda s: drawn.push(im,s,.09,9))
