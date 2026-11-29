import numpy as np
from PIL import Image
SRC='../sources/'
ORDER=[f'{i:04d}' for i in range(1,18)]+['0018']+[f'0018_{i:02d}' for i in range(1,8)]+['0019']+[f'0019_{i:02d}' for i in range(1,8)]+[f'{i:04d}' for i in range(20,52)]
def load(k):
    im=Image.open(SRC+f'valsas_{k}.png').convert('RGB')
    if im.size[0]>2000: im=im.resize((1080,1920),Image.BOX)
    else: im=im.resize((1080,1920),Image.LANCZOS)
    return np.asarray(im).astype(np.float32)

if __name__=='__main__':
    # build/frames.npz: every main frame and devil in-between at 1080x1920
    np.savez_compressed('frames.npz',**{k:load(k).astype(np.uint8) for k in ORDER})
