"""Remove the light halo a cutout keeps from its sheet background: every pixel that is not fully opaque
takes the colour of the nearest opaque pixel (alpha unchanged), and the outer 1 px of alpha is shaved."""
import numpy as np, cv2, sys
from PIL import Image
for f in sys.argv[1:]:
    a=np.array(Image.open(f)).copy(); al=a[...,3]
    solid=(al>=250).astype(np.uint8)
    _,lab=cv2.distanceTransformWithLabels(1-solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(solid>0); idx=np.zeros(lab.max()+1,int)
    # map each label to a solid pixel coordinate
    lab_s=lab[ys,xs]; idx[lab_s]=np.arange(len(ys))
    near=idx[lab]; m=al<250
    a[m,:3]=a[ys[near[m]],xs[near[m]],:3]
    a[...,3]=cv2.erode(al,np.ones((2,2),np.uint8))
    Image.fromarray(a).save(f)
