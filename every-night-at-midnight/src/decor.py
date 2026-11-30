import sys
import numpy as np, os
from PIL import Image, ImageDraw
import frame as fr
import comp
from load import ORDER
Y0,X0=429,9
def decor(ys,yb):
    o=Image.fromarray(np.clip(fr.out,0,255).astype('uint8'))
    fr.title(o,'Cinzel.ttf',28,86,10,9,ys,yb)
    a=np.asarray(o).astype(float); fr.age_gold(a,0,Y0); fr.age_gold(a,Y0+1062,1920)
    return Image.fromarray(a.astype('uint8'))
SEQ=['0001']*5+ORDER[1:]+['0051']*3
assert len(SEQ)==72, len(SEQ)
if __name__=='__main__':
    ys,yb=int(sys.argv[1]),int(sys.argv[2])
    D=decor(ys,yb); D.save('decor.png')
    if len(sys.argv)>3:
        os.makedirs('out',exist_ok=True); cache={}
        for i,k in enumerate(SEQ):
            if k not in cache:
                c,_=comp.comp(k); f=D.copy(); f.paste(Image.fromarray(np.clip(c,0,255).astype('uint8')),(X0,Y0)); cache[k]=f
            cache[k].save(f'out/f{i:02d}.png')
        print('done',len(SEQ))
