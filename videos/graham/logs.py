"""The FBI's own pages, filmed: the camera goes to the line and a marker runs over it. Coordinates on a 1000-wide page."""
import os,sys,subprocess,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/log_'; O=D+'/assets/cards/'; W,H,F=1920,1080,25
# name: (page, rects, seconds per rect, start, seconds, [view width], [label])
L=dict(
 l_head=('0116',[(270,241,745,262)],1.2,1.0,10,760), l_640=('0116',[(122,340,830,360),(270,360,862,379),(270,380,852,398),(270,399,790,418),(270,419,612,438)],1.0,.6,16,820), l_726=('0116',[(122,755,682,775)],.8,.5,10,700),
 l_1106=('0116',[(112,893,828,912),(270,913,597,932)],.7,.5,10,760), l_1127=('0116',[(112,992,850,1011),(270,1012,862,1031),(270,1032,608,1051)],.8,.4,12,780),
 l_1136=('0117',[(112,181,720,203)],.9,.5,12,720), l_1149=('0117',[(112,221,792,242)],.9,.4,10,740), l_1153=('0117',[(112,260,574,281)],.7,.4,8,700), l_1157=('0117',[(112,300,755,320)],.7,.3,8,700), l_1201=('0117',[(112,338,838,359)],.7,.3,8,760),
 l_1203=('0117',[(112,379,816,398),(270,399,352,418)],.7,.5,10,720), l_1207=('0117',[(112,436,742,457)],1.0,.6,14,640), l_133=('0117',[(112,711,850,732)],.9,.5,12,740), l_321=('0117',[(112,928,716,949)],.8,.3,8,740), l_342=('0117',[(112,1067,870,1087),(270,1088,406,1107)],.8,.3,10,760),
 l_doesnt=('0142',[(225,722,776,742),(106,741,492,761)],1.0,.4,14,700), l_denied=('0142',[(225,840,850,860),(106,860,778,880)],.9,.3,14,740),
 l_reason=('0143',[(236,322,800,342),(120,342,836,361),(120,361,436,380),(456,361,856,380),(790,380,838,400),(120,400,640,419),(660,400,836,419),(120,419,236,439)],[(.0,2.3),(2.3,3.4),(6.0,1.9),(8.3,1.4),(10.1,.3),(10.4,2.0),(12.9,.7),(13.5,.5)],0,24,800), l_reason2=('0143',[(428,361,872,380),(120,380,838,400),(120,400,560,419),(660,400,836,419),(120,419,560,439)],1.7,.2,20,800),
 l_memo=('memo',[(366,264,912,284)],1.3,.8,14,740), l_three=('stories',[(110,888,870,908),(52,909,372,928)],.9,.4,12,800), l_s1=('stories',[(326,929,880,949),(52,950,402,969)],.8,.3,10,780), l_s2=('stories',[(410,950,862,969),(52,970,588,990)],.8,.3,10,780), l_s3=('stories',[(600,970,892,990),(52,990,846,1010)],.8,.3,12,780),
 l_school=('school',[(266,332,787,352),(266,352,772,371),(266,372,808,391),(266,393,785,411),(266,413,496,432)],2.35,.1,20,760), l_june=('school',[(266,473,724,493),(266,494,822,513),(266,514,484,533)],1.9,.2,14,740), l_schoolwide=('school',[],1,1,10,960),
 l_prosec=('0111',[(111,1025,847,1044),(111,1045,797,1064)],1.1,.5,12,780), l_report=('report',[],1,1,10,980), l_teletype=('teletype',[],1,1,10,980))
def page(n):
    g=cv2.imread(I+n+'.jpg',0); 
    if n=='0116': g[1306:1356,536:1046]=252                                                          # a street address where people still live
    if n=='0142': k=g.shape[1]/1000; g[int(140*k):int(562*k),int(60*k):int(930*k)]=252                # how the device was put together, and an address: never on screen
    g=cv2.GaussianBlur(g,(0,0),.9).astype(np.float32)/255; g=g[...,None]
    ink=np.array([30,32,40],np.float32); pap=np.array([238,232,218],np.float32); im=ink+(pap-ink)*g
    h,w=im.shape[:2]; r=np.random.default_rng(len(n)); nz=cv2.resize(r.standard_normal((h//24,w//24)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return (im+nz[...,None]*3.0).clip(0,255)
def go(n):
    pg,R,step,t0,dur,vw=L[n]; im=page(pg); h,w=im.shape[:2]; k=w/1000; N=int(dur*F)
    if R and pg in('0116','0117'): cx=(95+max(r[2] for r in R))/2; vw=max(vw,(max(r[2] for r in R)-95)*1.1); y0=min(r[1] for r in R); y1=max(r[3] for r in R); cy=(y0+y1)/2+18
    elif R: cx=(min(r[0] for r in R)+max(r[2] for r in R))/2; y0=min(r[1] for r in R); y1=max(r[3] for r in R); cy=(y0+y1)/2+18
    else: cx,cy=500,420
    a=(500+(cx-500)*.5,cy-70 if R else 300,min(1120,vw*1.38)); b=(cx,cy,vw)
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',O+n+'.mp4'],stdin=subprocess.PIPE)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); light=np.clip(1.08-.62*(((xx-W*.5)/(W*.72))**2+((yy-H*.48)/(H*.80))**2),.28,1.08)[...,None]; done=im.copy(); mk=np.array([1.0,.86,.30],np.float32); fixed=0
    for f in range(N):
        t=f/F; e=min(1,t/2.4); e=e*e*(3-2*e); slow=1-.035*t/dur
        x,y,v=[a[i]+(b[i]-a[i])*e for i in range(3)]; v*=slow
        for i,r in enumerate(R):                                                                       # marker
            q=np.clip((t-step[i][0])/step[i][1],0,1) if isinstance(step,list) else np.clip((t-t0-i*step)/(step*.92),0,1)
            if q<=0: break
            if i<fixed: continue
            x0,y0_,x1,y1_=[int(c*k) for c in r]; xe=int(x0+(x1-x0)*q); done[y0_-3:y1_+3,x0-6:xe+6]=im[y0_-3:y1_+3,x0-6:xe+6]*mk
            if q>=1: fixed=i+1
        s=W/(v*k); th=np.deg2rad(-.7); M=np.array([[s*np.cos(th),-s*np.sin(th),0],[s*np.sin(th),s*np.cos(th),0]],np.float32); M[:,2]=[W/2-(M[0,0]*x*k+M[0,1]*y*k),H/2-(M[1,0]*x*k+M[1,1]*y*k)]
        o=cv2.warpAffine(done,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(20,20,24)); p.stdin.write((o*light).clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    t=[n for n in (sys.argv[1:] or L) if sys.argv[1:] or not os.path.exists(O+n+'.mp4')]
    with ProcessPoolExecutor(2) as e:
        for n in e.map(go,t): print(n,end=' ',flush=True)
