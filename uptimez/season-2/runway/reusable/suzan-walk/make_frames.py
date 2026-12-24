"""Suzan walks, reusable: the start and end frame for Runway, from her picked sheet (suzan_sheet_picked.jpg, first figure). Magenta ground: her dress and shoes are green."""
import sys, os; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H_,'..','..','..','ruby-tv','02-suzan','film')]
from ruby_tv_1_2_boards_v5 import *
O=H_+'/'; MAG=(214,28,226)
c=FACE[118:835,12:428]; Z=5; big=cv2.resize(c,None,fx=Z,fy=Z,interpolation=cv2.INTER_LANCZOS4)
for _ in range(2): big=cv2.bilateralFilter(big,9,22,7)
bl=cv2.GaussianBlur(big,(0,0),4.2); big=np.clip(big*1.9-bl*.9,0,255).astype(np.uint8); big=cv2.bilateralFilter(big,7,18,5)
bgc=np.median(c[:30].reshape(-1,3),0); d=np.abs(big.astype(int)-bgc).max(2); near=(d<20).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(near,connectivity=4)
bg=np.zeros_like(near)
for i in range(1,n):
    x,y,w,h,a=s[i]
    if x==0 or y==0 or x+w==big.shape[1] or y+h==big.shape[0] or (a>1500 and y>380*Z and x<150*Z): bg[l==i]=1      # the ground, and the gap inside the suitcase handle
fg=1-bg; n,l,s,_=cv2.connectedComponentsWithStats(fg); fg=(l==1+s[1:,4].argmax()).astype(np.uint8)
rim=(fg-cv2.erode(fg,cv2.getStructuringElement(2,(25,25))))>0; dk=cv2.erode(big,cv2.getStructuringElement(2,(13,13))); big[rim]=dk[rim]      # the sharpened line's pale halo goes
a=cv2.GaussianBlur(cv2.erode(fg,cv2.getStructuringElement(2,(9,9)))*255,(5,5),0); ys,xs=np.nonzero(a>99); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); f=np.dstack([big,a])[y0:y1+1,x0:x1+1]
W_,H_=1080,1920; hgt=1330; k=hgt/f.shape[0]; f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); im=np.full((H_,W_,3),MAG,np.uint8); x=(W_-f.shape[1])//2; y=1640-f.shape[0]; q=f[...,3:]/255.
im[y:y+f.shape[0],x:x+f.shape[1]]=(im[y:y+f.shape[0],x:x+f.shape[1]]*(1-q)+f[...,:3]*q).astype(np.uint8); print(f.shape,'left',x,'right',W_-x-f.shape[1])
cv2.imwrite(O+'suzan_walk_first.png',im); e=im.copy(); e[0,0]=(213,28,226); cv2.imwrite(O+'suzan_walk_last.png',e,[cv2.IMWRITE_PNG_COMPRESSION,7])
cv2.imwrite(os.path.join(OUT,'suzan_walk_frames.jpg'),np.hstack([cv2.resize(im,(620,1102),interpolation=3),cv2.resize(im[y:y+551,x+250:x+870],(620,551)) if 0 else np.vstack([im[y:y+551,x+180:x+800],im[y+780:y+1331,x:x+620]])]))
