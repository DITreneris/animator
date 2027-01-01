import glob
from PIL import Image
import numpy as np
for f in sorted(glob.glob('/tmp/aud/r15/1.1h*.png')):
    a=np.array(Image.open(f).convert('RGB')).astype(int)[150:420,:300]
    m=(abs(a-(24,37,69)).sum(2)<30); print(f[-7:-4],"screen left px",np.where(m.any(0))[0].min())
