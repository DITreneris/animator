import cv2, numpy as np
G="gemini/received_17dec/point/"
w=cv2.imread("gemini/point_1_7_work.png"); a=cv2.imread(G+"point_1_7_aligned.png")
d=cv2.absdiff(a,w).max(2); mk=(d>28).astype(np.uint8)*255
box=np.zeros_like(mk); box[880:1420,395:845]=255; box[880:1015,735:845]=0; mk&=box
mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); mk=cv2.dilate(mk,np.ones((15,15),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(mk); keep=np.zeros_like(mk)
for i in range(1,n):
    if st[i,4]>1500: keep[lab==i]=255
f=cv2.GaussianBlur(keep,(0,0),3).astype(np.float32)[...,None]/255
out=(a*f+w*(1-f)).astype(np.uint8)
cv2.imwrite(G+"point_1_7_mask.png",keep); cv2.imwrite("stills/ctm_1.7p_plain.png",out)
v=w.copy(); v[keep>0]=(v[keep>0]*0.5+np.array([0,0,255])*0.5).astype(np.uint8)
s=cv2.hconcat([cv2.resize(v,(540,960)),cv2.resize(out,(540,960))]); cv2.imwrite("/tmp/gk/c17.png",s)
cv2.imwrite("/tmp/gk/c17_270.png",cv2.resize(out,(270,480),interpolation=cv2.INTER_AREA))
