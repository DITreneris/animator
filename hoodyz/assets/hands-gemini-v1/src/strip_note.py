"""Remove the sticky note from a her_G3/G4 cutout, keep hand, thumb and cuff.
The note is the quad around its yellow area; everything in that quad that is not
within 12 px of skin or cuff colour (the hand's own outline) is erased."""
import numpy as np, sys, cv2
from PIL import Image
src,dst=sys.argv[1:3]
a=np.array(Image.open(src)).astype(np.int32); A=a[...,3]>40; r,g,b=a[...,0],a[...,1],a[...,2]
yel=A&(r>200)&(g>180)&(b<200)&(r-b>50)
skin=A&(r>150)&(g>90)&(g<185)&(b<140)&(r-b>55)&~yel
robe=A&(b>110)&(r>90)&(g<150)&(b-g>20)
n,lab,st,_=cv2.connectedComponentsWithStats(yel.astype(np.uint8),8); i=1+np.argmax(st[1:,4])
ys,xs=np.where(lab==i); rect=cv2.minAreaRect(np.stack([xs,ys],1).astype(np.float32))
(cx,cy),(w,h),ang=rect; quad=np.zeros(A.shape,np.uint8)
cv2.fillPoly(quad,[cv2.boxPoints(((cx,cy),(w+26,h+26),ang)).astype(np.int32)],1)
core=cv2.morphologyEx((skin|robe).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))   # drop thin anti-aliased fringes
skin=skin&(core>0); robe=robe&(core>0)
hand=cv2.dilate(core,np.ones((25,25),np.uint8))>0
keep=A&~((quad>0)&~hand)&~yel
n,lab,st,_=cv2.connectedComponentsWithStats(keep.astype(np.uint8),8); keep2=np.zeros_like(keep)
for i in range(1,n):
    m=lab==i
    if (m&(skin|robe)).sum()>200: keep2|=m
out=a.copy(); out[...,3]=np.where(keep2,a[...,3],0)
ys,xs=np.where(out[...,3]>40); out=out[ys.min()-4:ys.max()+5,xs.min()-4:xs.max()+5]
Image.fromarray(out.astype(np.uint8)).save(dst)
