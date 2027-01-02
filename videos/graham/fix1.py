"""Gate B, round one: privacy and clean-up on finished plates (tags, initials, a half portrait). Run after plates.py."""
import cv2,numpy as np,os
I=os.path.dirname(os.path.abspath(__file__))+'/assets/img/'
def blur(n,x0,y0,x1,y1,s=11):
    f=I+n+'.jpg'; im=cv2.imread(f); m=np.zeros(im.shape[:2],np.float32); cv2.rectangle(m,(x0,y0),(x1,y1),1,-1); m=cv2.GaussianBlur(m,(0,0),5)[...,None]; cv2.imwrite(f,(im*(1-m)+cv2.GaussianBlur(im,(0,0),s)*m).astype(np.uint8),[1,93])
def ink(n,x0,y0,x1,y1):
    f=I+n+'.jpg'; im=cv2.imread(f); r=im[y0:y1,x0:x1]; g=cv2.cvtColor(r,6).astype(np.float32); q=(g>cv2.GaussianBlur(g,(0,0),25)+12).astype(np.uint8); q=cv2.dilate(q,np.ones((9,9))); m=np.zeros(im.shape[:2],np.uint8); m[y0:y1,x0:x1]=q*255; cv2.imwrite(f,cv2.inpaint(im,m,7,cv2.INPAINT_TELEA),[1,93])
blur('c_case2',1135,345,1335,585); blur('c_case',1005,400,1150,600,9); blur('c_weigh',770,262,890,375,7); ink('c_chutecase',745,385,890,465); blur('c_weigh',940,850,1060,915,7)
im=cv2.resize(cv2.imread(I+'t_executed.jpg'),(2112,1188),interpolation=cv2.INTER_CUBIC); h,w=im.shape[:2]; pap=np.median(im[20:60,1900:2080].reshape(-1,3),0); im[int(h*.475):,int(w*.58):]=pap; im=im[0:int(h*.92),int(w*.06):int(w*.06)+int(w*.92)]; im=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC); cv2.imwrite(I+'c_t_executed.jpg',im,[1,93])
