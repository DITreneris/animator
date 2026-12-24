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
# S and D: Gemini left the note in her hand blank; it says "u up?" as in the rest of the film
from PIL import ImageDraw, ImageFont
def write_note(a,quad):
    W_,H_=400,280; c=Image.new('L',(W_,H_),0); d=ImageDraw.Draw(c)
    f=ImageFont.truetype('../fonts/Caveat_700Bold.ttf',150); d.text((W_*.45,H_*.5),"u up?",font=f,fill=255,anchor='mm')
    M=cv2.getPerspectiveTransform(np.float32([[0,H_],[0,0],[W_,0],[W_,H_]]),np.float32(quad))
    t=cv2.warpPerspective(np.array(c),M,(1080,1080)).astype(np.float32)/255
    s=a.astype(int); paper=(s[...,0]>200)&(s[...,1]>170)&(s[...,2]<190)   # never over her fingers
    t*=cv2.GaussianBlur(paper.astype(np.float32),(0,0),1)
    ink=np.array([20,22,40],np.float32)
    return (a*(1-t[...,None])+ink*t[...,None]).astype(np.uint8)
for n,q in [('S',[[185,666],[171,522],[378,501],[393,646]]),('D',[[193,671],[182,527],[401,509],[412,654]])]:
    p=np.array(Image.open(f'yeplate_{n}.png')); p[...,:3]=write_note(p[...,:3],q); Image.fromarray(p).save(f'yeplate_{n}.png')
# round 2 (audit): R1 tug of war, R2 robot lifts the pencil and her fingers stay pinched, R3 slow deadpan look
for n in ['R1','R2','R3']: save(L(n),n)
# W2 (regenerated to match R1-R3: small "ye", "u up?" on the desk): bare pad + text revealed left to right
W2=L('W2'); t2=textmask(W2,465,766,550,832); t2d=cv2.dilate(t2.astype(np.uint8),np.ones((5,5),np.uint8))>0
A2=W2.astype(int); padc=np.median(A2[760:835,440:620][(A2[760:835,440:620,0]>225)&(A2[760:835,440:620,2]<180)],0)
b2=W2.copy(); b2[t2d]=padc.astype(np.uint8); save(b2,'W2')
Image.fromarray(np.dstack([W2,(t2d*255).astype(np.uint8)])).save('yeplate_W2text.png')
