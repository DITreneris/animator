import sys
import numpy as np
from PIL import Image
from load import ORDER
Z=np.load('frames.npz')
Y0,Y1,X0,X1=429,1491,9,1071
SET=['0001','0003','0012','0017','0020','0024','0029','0033','0037','0042','0048','0010','0026']
S=np.stack([Z[k][Y0:Y1,X0:X1].astype(np.float32) for k in SET])
plate=np.median(S,0)
np.save('plate.npy',plate); Image.fromarray(plate.astype(np.uint8)).save('plate.png')
