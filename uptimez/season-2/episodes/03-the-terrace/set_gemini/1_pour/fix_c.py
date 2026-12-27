"""C lost the glass's bowl: it is laid back from B (same camera) wherever C shows neither wine nor skin."""
import cv2, numpy as np
B,C=cv2.imread("B.png"),cv2.imread("C.png"); x0,y0=660,1120
poly=np.array([(182,48),(303,52),(311,120),(300,160),(280,178),(200,178),(176,150),(168,110)])+(x0,y0)
m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(m,[poly],1)
def wine(I): h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); return ((h[...,0]>158)&(h[...,1]>150)&(h[...,2]<185)&(h[...,2]>60)).astype(np.uint8)
def skin(I): h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); return ((h[...,0]<16)&(h[...,1]>70)&(h[...,2]>200)).astype(np.uint8)
k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); keep=cv2.dilate(wine(C),k(13))|cv2.dilate(skin(C),k(13)); bw=cv2.dilate(wine(B),k(11))
u=(m&(1-keep)); f=np.where((u>0)&(bw==0),1.,0.).astype(np.float32); f=cv2.GaussianBlur(f,(3,3),0)[...,None]; O=(B*f+C*(1-f)).astype(np.uint8); cv2.imwrite("C_fixed.png",O)
cv2.imwrite("/tmp/cf.png",cv2.resize(O[y0:y0+520,x0:x0+420],None,fx=2,fy=2))
