"""Fit a Gemini key's pad to KEY 1's pad: below the pad top (y 772) the drawing is squeezed toward the pad's
right edge and top so the pad's left and bottom edges land where KEY 1 has them; above, nothing moves."""
import numpy as np, cv2, sys
from PIL import Image
src,dst,L,B=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
L1,R,T,B1=338.,832.,772.,1025.
a=np.array(Image.open(src).convert('RGB'))
H,W=a.shape[:2]
sx=(R-L1)/(R-L); sy=(B1-T)/(B-T)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
t=np.clip((yy-T)/80.,0,1)
sxy=1+(sx-1)*t; syy=np.where(yy>T,sy,1.)
mx=R+(xx-R)/sxy; my=np.where(yy>T,T+(yy-T)/syy,yy)
out=cv2.remap(a,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
Image.fromarray(out).save(dst)
