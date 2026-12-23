"""Registered Gemini key -> film plate (v7layers/key_<K>.png): the key's pixels where the hands, arms and props are,
the film's own pixels (alpha 0) over the animated heads, the pigeon, bubbles and anything above the action band."""
import numpy as np, cv2
from PIL import Image
D='/home/claude/animator/hoodyz/gave-my-ai-my-phone-at-2-am/v6/v7layers/'
def ell(m,c,r): cv2.ellipse(m,c,r,0,0,360,0,-1)
def rect(m,x0,y0,x1,y1,v=0): m[y0:y1,x0:x1]=v
for k in ['A1','A1h','A1t','A2','B1','B2','B3','B4','B4n','B5','E','C1','C2']:
    a=np.array(Image.open(f'reg_{"B2" if k=="E" else k[:2]}.png').convert('RGB'))
    m=np.zeros((1080,1080),np.uint8)
    if k[0]=='A':   # only his skin and its outline: phone, screen and background stay the film's
        A_=a.astype(int); r,g_,b=A_[...,0],A_[...,1],A_[...,2]
        skin=(r>200)&(g_>160)&(b>120)&(r-b>30)
        zone=np.zeros((1080,1080),bool); zone[380:,:330]=True; zone[640:,600:]=True
        skin=cv2.morphologyEx((skin&zone).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
        n_,l_,st_,_=cv2.connectedComponentsWithStats(skin,8); sk=np.zeros_like(skin)
        for i in range(1,n_):
            if st_[i,4]>1500: sk|=(l_==i).astype(np.uint8)
        near=cv2.dilate(sk,np.ones((15,15),np.uint8))>0
        dark=(r+g_+b<200)
        hand=(sk>0)|(near&dark&zone)
        hand=cv2.morphologyEx(hand.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        m[hand>0]=255
        if k=='A2': rect(m,600,640,1080,1080)   # thumb pulled back out of frame: nothing there
        if k=='A1h': rect(m,600,640,1080,1080)  # his left hand only
        if k=='A1t': rect(m,0,0,600,1080)       # his thumb only (slides in and out)
    elif k[0] in 'BE':
        rect(m,0,560,1080,1080,255)     # his head and the pigeon are drawn again over the key by the film
        rect(m,330,380,800,560,255)     # his shoulders whole from the key (the film redraws only his head)
        ell(m,(570,360),(215,165))      # no Gemini hair or face around the film's head
        if k=='B5': rect(m,800,280,1080,760)   # the film's pigeon
        if k=='E': rect(m,0,280,345,1080); rect(m,800,280,1080,760); rect(m,772,560,1080,722); rect(m,370,812,770,960)   # ending: his hands only; the film's robot, pigeon and heart pad
        ell(m,(175,470),(155,145))          # robot head
        A_=a.astype(int); neck=np.zeros((1080,1080),bool); neck[540:700,470:690]=True
        neck&=(A_[...,0]>150)&(A_[...,1]>90)&(A_[...,0]-A_[...,2]>30)   # Gemini's V-neck skin -> the film's dark collar
        a=a.copy(); a[cv2.dilate(neck.astype(np.uint8),np.ones((5,5),np.uint8))>0]=(10,13,30)
        if k=='B4': rect(m,700,440,1080,560,255); rect(m,905,280,1080,440)   # the raised note; pigeon head stays the film's
        if k=='B4n':   # the pigeon has the note: his raised hand empty, note and pigeon the film's
            rect(m,780,280,1080,760)
            A_=a.astype(int); note=(A_[...,0]>225)&(A_[...,1]>190)&(A_[...,2]<170); note[:,:700]=False; note[620:]=False
            m[cv2.dilate(note.astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
    else:
        rect(m,0,0,1080,1080,255)           # whole square: no seam through her note and shoulders
        ell(m,(500,315),(205,225))          # her head only (the film animates it)
        if k=='C1': rect(m,0,400,270,830,0)   # Gemini's own pigeon: the film's courier has already left

        ell(m,(905,420),(175,165))          # robot head
        if k=='C2':   # Gemini wrote "yes": paint its text out, set the film's "ye" in
            F=np.array(Image.open('C2ref.png').convert('RGB')).astype(int); A=a.astype(int)
            box=np.zeros((1080,1080),bool); box[700:900,330:700]=True
            padc=np.median(A[box&(A[...,0]>230)&(A[...,1]>200)&(A[...,2]<170)],0)
            pad=cv2.morphologyEx(((A[...,0]>230)&(A[...,1]>200)&(A[...,2]<170)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))>0
            pad=cv2.erode(pad.astype(np.uint8),np.ones((9,9),np.uint8))>0
            t=box&pad; a=a.copy(); a[t]=padc.astype(np.uint8)
            ft=t&(F.sum(2)<250); a[ft]=F[ft].astype(np.uint8)
    bottom={'A':1080,'B':955,'C':865,'E':955}[k[0]]; m[bottom:]=0
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2 if k[0]=='A' else 5)
    Image.fromarray(np.dstack([a,al.astype(np.uint8)])).save(D+f'key_{k}.png')
print('ok')
