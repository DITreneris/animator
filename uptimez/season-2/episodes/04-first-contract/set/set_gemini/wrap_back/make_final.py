import cv2, numpy as np
W=cv2.imread('gemini/order_1/work_don_from_behind.png'); T=cv2.imread('/mnt/user-data/uploads/3d2434f4-image.jpg'); print(T.shape)
T=cv2.resize(T,(1080,1920),interpolation=cv2.INTER_AREA)
g=lambda a:cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('float32')
m=np.eye(2,3,dtype='float32'); mask=np.full((1920,1080),255,'uint8'); mask[0:1300,240:840]=0
cc,m=cv2.findTransformECC(g(W),g(T),m,cv2.MOTION_AFFINE,(3,200,1e-6),mask,5); print('ecc',cc,m)
O=cv2.warpAffine(T,m,(1080,1920),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
# our own drawn seal back over Gemini's (its magnifier lost the tick)
x0,y0,x1,y1=608,1255,722,1378
print('seal diff',np.abs(W[y0:y1,x0:x1].astype(int)-O[y0:y1,x0:x1]).mean())
A=np.zeros((1920,1080),'uint8'); cv2.ellipse(A,(664,1314),(56,58),0,0,360,255,-1); A=cv2.GaussianBlur(A,(9,9),0)[...,None]/255.
F=(W*A+O*(1-A)).round().astype('uint8'); cv2.imwrite('gemini/order_1/4.3_final.png',F)
c=lambda a:cv2.resize(a[1200:1420,540:840],None,fx=2,fy=2)
cv2.imwrite('/tmp/seal.png',np.hstack([c(W),c(O),c(F)]))
