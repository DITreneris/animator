import cv2,numpy as np
g=cv2.imread('K33_gemini_1.png'); r=cv2.imread('K33_ref_don.png')
src=np.float32([[412,1012],[675,1015],[665,1375],[415,1373]])
rq=np.zeros(r.shape[:2],np.uint8); cv2.fillConvexPoly(rq,src.astype(np.int32),255)
side=np.zeros_like(rq); side[1060:1300,380:462]=255; side[1060:1300,628:710]=255
r[(side>0)]=(213,114,50)
dst=np.float32([[638,890],[842,908],[792,1390],[580,1375]])
M=cv2.getPerspectiveTransform(src,dst)
w=cv2.warpPerspective(r,M,(1080,1920),flags=cv2.INTER_AREA)
quad=np.zeros(g.shape[:2],np.uint8); cv2.fillConvexPoly(quad,dst.astype(np.int32),255)
skin=cv2.inRange(cv2.cvtColor(g,cv2.COLOR_BGR2HSV),(5,60,150),(25,200,255))
skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
keep=cv2.dilate(skin,np.ones((13,13),np.uint8)); keep[1060:1240,:]=0
o=g.copy(); o[quad>0]=w[quad>0]
cv2.polylines(o,[dst.astype(np.int32)],True,(38,30,36),7,cv2.LINE_AA)
o[keep>0]=g[keep>0]
o[1120:1165,772:792]=(213,114,50)
cv2.imwrite('K33_A_plan.png',o)
cv2.imwrite('/tmp/K33_A_crop.png',o[860:1500,520:900])
