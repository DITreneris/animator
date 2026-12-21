import numpy as np, cv2, sys
from PIL import Image
ref=np.array(Image.open('/mnt/user-data/uploads/89c4d668-image.jpg').convert('L').resize((1080,1080))).astype(np.float32)
for p in sys.argv[1:]:
    im=Image.open('/mnt/user-data/uploads/'+p).convert('RGB'); s=1080/im.size[0]
    a=np.array(im.resize((1080,int(im.size[1]*s)))); gray=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
    # init: scale guess via head size; use ECC on blurred images, upper area (head) only weighted
    best=None
    for sc0 in [1.0,1.1,1.2,1.3]:
        W=np.array([[sc0,0,(1-sc0)*540],[0,sc0,(1-sc0)*300]],np.float32)
        try:
            cc,W2=cv2.findTransformECC(cv2.GaussianBlur(ref,(0,0),4),cv2.GaussianBlur(gray,(0,0),4),W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),None,5)
        except cv2.error: continue
        if best is None or cc>best[0]: best=(cc,W2)
    cc,W2=best; print(p,round(cc,3),W2.round(3).tolist())
    out=cv2.warpAffine(a,W2,(1080,1080),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    Image.fromarray(out).save('reg_'+p.split('-')[0]+'.png')
