"""Registered Gemini key -> film plate (v7layers/key_<K>.png): the key's pixels where the hands, arms and props are,
the film's own pixels (alpha 0) over the animated heads, the pigeon, bubbles and anything above the action band."""
import numpy as np, cv2
from PIL import Image
D='/home/claude/animator/hoodyz/gave-my-ai-my-phone-at-2-am/v6/v7layers/'
def ell(m,c,r): cv2.ellipse(m,c,r,0,0,360,0,-1)
def rect(m,x0,y0,x1,y1,v=0): m[y0:y1,x0:x1]=v
for k in ['A1','A2','B1','B2','B3','B4','B5','C1','C2']:
    a=np.array(Image.open(f'reg_{k}.png').convert('RGB'))
    m=np.zeros((1080,1080),np.uint8)
    if k[0]=='A':
        rect(m,0,380,300,1080,255); rect(m,650,690,1080,1080,255)
    elif k[0]=='B':
        rect(m,0,560,1080,1080,255)
        if k=='B5': ell(m,(570,395),(180,180))   # head only: his hand is just under the chin
        else: ell(m,(570,425),(180,218))          # his head and collar
        ell(m,(175,470),(155,145))          # robot head
        if k=='B4': rect(m,700,440,1080,560,255); rect(m,905,280,1080,440)   # the raised note; pigeon head stays the film's
        else: rect(m,790,280,1080,720)      # pigeon
    else:
        rect(m,0,520,1080,1080,255)
        ell(m,(500,330),(235,265))          # her head
        ell(m,(905,420),(175,165))          # robot head
        if k=='C2':   # Gemini wrote "yes": paint its text out, set the film's "ye" in
            F=np.array(Image.open('C2ref.png').convert('RGB')).astype(int); A=a.astype(int)
            box=np.zeros((1080,1080),bool); box[700:900,330:700]=True
            padc=np.median(A[box&(A[...,0]>230)&(A[...,1]>200)&(A[...,2]<170)],0)
            pad=cv2.morphologyEx(((A[...,0]>230)&(A[...,1]>200)&(A[...,2]<170)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))>0
            pad=cv2.erode(pad.astype(np.uint8),np.ones((9,9),np.uint8))>0
            t=box&pad; a=a.copy(); a[t]=padc.astype(np.uint8)
            ft=t&(F.sum(2)<250); a[ft]=F[ft].astype(np.uint8)
    bottom={'A':1000,'B':955,'C':865}[k[0]]; m[bottom:]=0
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),5)
    Image.fromarray(np.dstack([a,al.astype(np.uint8)])).save(D+f'key_{k}.png')
print('ok')
