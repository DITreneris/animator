import numpy as np, cv2, sys
from PIL import Image
src,ref,out=sys.argv[1:4]
R=np.array(Image.open(ref).convert('L').resize((540,540))).astype(np.float32)
im=Image.open(src).convert('RGB').resize((1080,1080),Image.LANCZOS); A=np.array(im)
G=cv2.cvtColor(A,cv2.COLOR_RGB2GRAY); G=cv2.resize(G,(540,540)).astype(np.float32)
best=None
for s in [1.0,0.92,1.08]:
  W=np.array([[s,0,(1-s)*270],[0,s,(1-s)*270]],np.float32)
  try: cc,W2=cv2.findTransformECC(cv2.GaussianBlur(R,(0,0),2),cv2.GaussianBlur(G,(0,0),2),W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,150,1e-6),None,3)
  except cv2.error: continue
  if best is None or cc>best[0]: best=(cc,W2)
cc,W2=best; W2[:,2]*=2
print(out,round(cc,3),W2.round(3).tolist())
Image.fromarray(cv2.warpAffine(A,W2,(1080,1080),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)).save(out)
