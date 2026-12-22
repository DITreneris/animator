# v7 her "ye" beat: four Gemini frames (uploads 22 Dec) registered to C1ref by reg.py, used as full plates
# pose to pose. W writes, S her AI snatches, E she looks at her empty hand, D deadpan at her AI.
import numpy as np, cv2
from PIL import Image
L=lambda n: np.array(Image.open(f'src_ye_reg_{n}.png').convert('RGB'))
def save(a,name):
    al=np.full(a.shape[:2],255,np.uint8)
    r=np.clip(np.arange(1080)/30.,0,1); r=np.minimum(r,r[::-1])   # soft top and bottom seam into the film
    al=(al*r[:,None]).astype(np.uint8)
    Image.fromarray(np.dstack([a,al])).save(f'yeplate_{name}.png')
def textmask(a,x0,y0,x1,y1):
    m=np.zeros(a.shape[:2],bool); s=a[y0:y1,x0:x1].astype(int).sum(2)<200; m[y0:y1,x0:x1]=s; return m
W,S,E,D=L('W'),L('S'),L('E'),L('D')
# W: the written word is revealed left to right in the film, so plate = bare pad + text layer
t=textmask(W,355,745,560,852)
bare=cv2.inpaint(W,(cv2.dilate(t.astype(np.uint8),np.ones((5,5),np.uint8))*255),5,cv2.INPAINT_TELEA)
save(bare,'W'); Image.fromarray(np.dstack([W,(cv2.dilate(t.astype(np.uint8),np.ones((3,3),np.uint8))*255)])).save('yeplate_Wtext.png')
save(S,'S'); save(E,'E')
# D: Gemini left the pad blank; it keeps the "ye" from E
te=cv2.dilate(textmask(E,440,742,620,840).astype(np.uint8),np.ones((3,3),np.uint8))>0
D2=D.copy(); D2[te]=E[te]; save(D2,'D')
