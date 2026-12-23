"""Hands without their pencil, same canvas (so anchors measured on the full PNG still hold).
R4: keep only the claw shape. R7: erase the pencil band except the white fingers on it and their outline."""
import numpy as np, cv2
from PIL import Image
a=np.array(Image.open('myai_R4_bold.png')); n,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>20).astype(np.uint8),8)
claw=1+np.argmin([s[1] if s[4]>5000 else 1e9 for s in st[1:]])     # the top shape
a[...,3]=np.where(cv2.dilate((lab==claw).astype(np.uint8),np.ones((3,3),np.uint8))>0,a[...,3],0)
Image.fromarray(a).save('myai_R4_bold_clawonly.png')
a=np.array(Image.open('myai_R7_bold.png')); r,g,b=[a[...,i].astype(int) for i in range(3)]
white=(a[...,3]>128)&(r>215)&(g>215)&(b>215)&(abs(r-b)<20)
white=cv2.morphologyEx(white.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
near=cv2.dilate(white,np.ones((15,15),np.uint8))>0
band=np.zeros(white.shape,bool); band[316:,:]=True
a[...,3]=np.where(band&~near,0,a[...,3])
n,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>20).astype(np.uint8),8)
big=1+np.argmax(st[1:,4]); a[...,3]=np.where(lab==big,a[...,3],0)
Image.fromarray(a).save('myai_R7_bold_nopencil.png')
