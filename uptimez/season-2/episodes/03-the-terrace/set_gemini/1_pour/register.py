"""Tomas's four takes of 25 Dec at 1080x1920; B, C, D share one camera (B = reference), A is the wide. Prints how far each is off."""
import cv2, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda n: cv2.resize(cv2.imread(os.path.join(H,n+".jpg")),(1080,1920),interpolation=cv2.INTER_AREA); g=lambda a: cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
B=rd("B_pour"); out={"B":B}; mask=np.zeros((1920,1080),np.uint8); mask[250:1100,0:470]=255
for k,n in (("C","C_splash"),("D","D_shock")):
    I=rd(n); m=np.eye(2,3,dtype=np.float32); cc,m=cv2.findTransformECC(g(B),g(I),m,cv2.MOTION_AFFINE,(3,200,1e-6),mask,5); print(k,round(cc,4),m.round(4).tolist()); out[k]=cv2.warpAffine(I,m,(1080,1920),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
A=rd("A_wide_cameraman"); out["A"]=A
o=cv2.ORB_create(6000); ka,da=o.detectAndCompute(g(A),None); kb,db=o.detectAndCompute(g(B),None); mt=cv2.BFMatcher(cv2.NORM_HAMMING,True).match(da,db); mt=sorted(mt,key=lambda x:x.distance)[:900]
M,inl=cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in mt if ka[x.queryIdx].pt[1]>250]),np.float32([kb[x.trainIdx].pt for x in mt if ka[x.queryIdx].pt[1]>250]),ransacReprojThreshold=4); print("A->B",M.round(3).tolist(),int(inl.sum()))
for k,v in out.items(): cv2.imwrite(os.path.join(H,k+".png"),v)
