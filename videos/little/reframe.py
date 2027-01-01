"""Second framings: a picture that stays longer is shown again from closer by (real crop of the same plate)."""
import os,sys,json,glob,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/'; W,H=2112,1188; FY=dict(west_memphis_p=.36,little_woods_p=.34,wall_all=.34,wall_a=.27,wall_b=.27,wall_c=.27,pasbridge=.5,river=.5,ingalls=.5,t_believe=.5,t_care=.5,t_afraid=.5,t_hood=.5,clara=.42,timeline=.5)
def go(a):
    n,k=a; im=cv2.imread(I+'c_'+n+'.jpg'); z=(1.16 if n[:2] in ('t_','n_') else 1.38)+.3*(k-2); fx,fy=.5,.40
    if 0:
        q=im.astype(np.int16); m=((q[...,2]-q[...,0]>105)&(q[...,2]>170)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9))); y,x=np.nonzero(m); fx,fy=(x.mean()/W,y.mean()/H) if len(x)>500 else (.5,.4); wd=(x.max()-x.min())/W if len(x)>500 else .5; z=min(z,.92/max(wd,.4))
    elif 0:
        fg=cv2.imread(I+'c_'+n+'.fg.png',-1); al=(fg[...,3]>128); g=im.astype(np.int16); col=(abs(g.max(2)-g.min(2))<70)&al; x=np.nonzero(col[300:700].sum(0)>150)[0]; fx=(x.min()+x.max())/2/W if len(x) else .5; fy=.33; z=1.8
    elif n in FY: fy=FY[n]
    elif n[:2]=='o_': fy=.72; fx=.42
    w,h=W/z,H/z; x=int(np.clip(fx*W-w/2,0,W-w)); y=int(np.clip(fy*H-h/2,0,H-h)); o=cv2.resize(im[y:y+int(h),x:x+int(w)],(W,H),interpolation=cv2.INTER_CUBIC); cv2.imwrite(I+f'c_{n}_r{k}.jpg',o,[1,92])
if __name__=='__main__':
    J=[tuple(x) for x in json.load(open(D+'/reframe.json'))]; J=[(n,k) for n,k in J if '--all' in sys.argv or not os.path.exists(I+f'c_{n}_r{k}.jpg') or os.path.getmtime(I+f'c_{n}_r{k}.jpg')<os.path.getmtime(I+f'c_{n}.jpg')]
    with ProcessPoolExecutor(3) as e: list(e.map(go,J))
    print(len(J),'second framings')
