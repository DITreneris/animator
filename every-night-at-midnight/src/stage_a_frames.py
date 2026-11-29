import sys
import numpy as np, os, shutil, subprocess
from PIL import Image
from place2 import onplate, S
from spin import smoke_layer
from comp2 import composite
from bridge import dist
import decor as build
from load import ORDER
dancers=[('0047',False)]+[(f'00{i}',True) for i in range(45,35,-1)]+[('0035',False)]+[(f'00{i}',False) for i in range(36,41)]
smokes=['0001_01','0001_02','0001_03','0001_04','0001_05','0002_01','0002_02','0002_03','0002_04','0002_05','0002_06','0002_07','0003_01','0003_02','0003_03','0003_04','0003_05']
seq=[('T%d'%(i+1),(d,m,s)) for i,((d,m),s) in enumerate(zip(dancers,smokes))]
mid=[k for k in ORDER if '0004'<=k[:4]<='0045' and k!='0046']
seq+=[(k,None) for k in mid]
frames=[]
for lab,spec in seq:
    if spec: d,m,s=spec; ti=int(lab[1:])-1; sl=smoke_layer(s); r={1:0.25,2:0.55,3:0.85}.get(ti,1.0); frames.append(onplate(d,m,(sl[0],sl[1]*r),1+0.109*ti/18))
    elif lab in S: frames.append(onplate(lab))
    else: frames.append(np.clip(composite(lab)[0],0,255))
labels=[l for l,_ in seq]; n=len(frames)
d=[dist(frames[i],frames[(i+1)%n]) for i in range(n)]
print(n,'frames'); print(' '.join(f'{l}:{x:.1f}' for l,x in zip(labels,d)))
D=build.decor(192,276)
shutil.rmtree('out11',ignore_errors=True); os.makedirs('out11')
for i,f in enumerate(frames):
    im=D.copy(); im.paste(Image.fromarray(f.astype('uint8')),(9,429)); im.save(f'out11/f{i:02d}.png')
open('seq11.txt','w').write('\n'.join(labels))
