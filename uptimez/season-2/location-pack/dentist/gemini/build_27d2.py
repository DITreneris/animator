"""27d2 empty surgery: Gemini's empty chair (take 2) patched into the 27c plate; cabinet behind the old sheet from take 1."""
import cv2, numpy as np
B=cv2.imread("gemini/27c_surgery_patient.jpg"); G=cv2.imread("gemini/27d2_surgery_empty_raw.jpg"); T1=cv2.imread("gemini/27d2_take1_REJECTED.jpg")
h,w=B.shape[:2]; s=w/1449
hsv=cv2.cvtColor(B,cv2.COLOR_BGR2HSV)
blue0=((hsv[...,0]>95)&(hsv[...,0]<125)&(hsv[...,1]>90)).astype(np.uint8)*255; blue0[:int(950*s)]=0
d=(np.abs(G.astype(int)-B.astype(int)).max(2)>30).astype(np.uint8)*255
d[:int(950*s)]=0; d[:int(1640*s), int(915*s):]=0
d=cv2.dilate(cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)),np.ones((15,15),np.uint8))|cv2.dilate(blue0,np.ones((21,21),np.uint8))
m=cv2.GaussianBlur(d,(0,0),4)[...,None]/255.0
E=(G*m+B*(1-m)).astype(np.uint8)
cab=np.zeros_like(d); cab[int(1450*s):int(1700*s), int(915*s):int(1449*s)]=255
white=cv2.dilate((cv2.cvtColor(G,cv2.COLOR_BGR2GRAY)>215).astype(np.uint8)*255,np.ones((7,7),np.uint8))
z=cv2.dilate(blue0,np.ones((61,61),np.uint8))&cab&(255-white)
m2=cv2.GaussianBlur(z,(0,0),3)[...,None]/255.0
F=(T1*m2+E*(1-m2)).astype(np.uint8)
cv2.imwrite("gemini/27d2_surgery_empty.jpg",F,[cv2.IMWRITE_JPEG_QUALITY,92])
cv2.imwrite("/tmp/dg/e.png",cv2.resize(F[int(1300*s):int(2150*s), int(600*s):],(679,680)))
print("changed vs 27c %.2f%%"%(100*(np.abs(F.astype(int)-B.astype(int)).max(2)>30).mean()))
