"""One Gemini key of the 2AM reaction close-up -> two layers in the film's 1080 crop space (frame y = G y + 560):
  plate_<k>.png : his torso, both arms, both hands and the pad as one piece; Gemini's own red line painted out;
                  soft edge only on the outer silhouette; the neck inside the collar painted collar-black.
  hand_<k>.png  : the writing hand and pencil again, matted against the pad yellow, to sit over the film's line."""
import numpy as np, cv2, sys, json
from PIL import Image
key,src,handpoly,penline=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),json.loads(sys.argv[4])
im=Image.open(src).convert('RGB'); im=im if im.size==(1080,1080) else im.resize((1080,1080),Image.LANCZOS)
g=np.array(im).astype(np.float32); r,gg,b=g[...,0],g[...,1],g[...,2]; H,W=r.shape
Y0=600
# top edge: 560 beside the chin (whole shoulders come from Gemini), 600 under the chin
xs_=np.arange(1080); Ytop=np.full(1080,470)   # whole shoulders and hood collar; the film redraws his head on top
YTOP=np.zeros((1080,1080),bool)
for x in range(1080): YTOP[:Ytop[x],x]=True
# ---- silhouette: everything that is not wall, desk, window or robot, below Y0
navy=(b>r+15)&(r<110)&(gg<110)&(r+gg+b>95)
dark=(r+gg+b<200)
skin=(r>230)&(gg>188)&(b>150)&(b<228)&(r-b>18)
pad=(r>235)&(gg>200)&(b>80)&(b<170)
pen=((r>220)&(gg>165)&(b<80))
strings=(r>210)&(gg>210)&(b>215)
red=(r>150)&(gg<110)&(b<130)&(r-gg>60)
red&=cv2.dilate(pad.astype(np.uint8),np.ones((15,15),np.uint8)).astype(bool)
fill=navy|skin|pad|pen|strings|red
fill[YTOP]=False
fillN=cv2.morphologyEx(fill.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
n,lab,st,cen=cv2.connectedComponentsWithStats(fillN,8)
body=np.zeros((H,W),bool)
for i in range(1,n):
    if st[i,4]>3000 and 150<cen[i][0]<860 and st[i,0]>40: body|=lab==i
# collar rows: everything between the leftmost and rightmost body pixel of the row (the inner hood is near black)
for y in range(470,720):
    xs=np.where(body[y])[0]
    if len(xs)>1: body[y,xs.min():xs.max()+1]=True
# fill holes (outlines inside), then grow by the outline width so the outer outline comes along
ff=np.pad(body.astype(np.uint8),1); m2=np.zeros((H+4,W+4),np.uint8); cv2.floodFill(ff,m2,(0,0),2)
holes=(ff[1:-1,1:-1]==0); body|=holes
grow=cv2.dilate(body.astype(np.uint8),np.ones((15,15),np.uint8))>0
sil=body|(grow&dark)
sil[YTOP]=False
# soft outer edge: alpha from darkness in the outer ring (the outline's own anti-aliasing), else 1
ring=sil&~cv2.erode(sil.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
L=(r+gg+b)/3
bgL=cv2.blur(np.where(sil,np.nan,L).astype(np.float32),(1,1))
alpha=sil.astype(np.float32)
alpha=cv2.GaussianBlur(alpha,(0,0),0.8)
alpha[YTOP]=0
# ---- paint out Gemini's red line on the pad (and the neck inside the collar)
pb=np.zeros((H,W),np.uint8); p0=np.array(penline[0],float);p1=np.array(penline[1],float);d=(p0-p1)/np.linalg.norm(p0-p1);p0e=tuple((p0+d*40).astype(int))
cv2.line(pb,p0e,tuple(penline[1]),1,44)   # the eraser end too
er=np.zeros((H,W),np.uint8); cv2.circle(er,tuple(penline[0]),45,1,-1)   # keep only the eraser end
redm=(red&(er==0)).astype(np.uint8); redm[:700]=0
out=np.clip(g,0,255).astype(np.uint8).copy()
# Gemini's line becomes pad paper: the line itself, then its reddish anti-aliased fringe (never the dark outlines)
ring=cv2.dilate(redm,np.ones((7,7),np.uint8)).astype(bool)
fringe=ring&((r-gg)>35)&((r+gg+b)>260)
out[(redm>0)|fringe]=(253,226,128)
neck=np.zeros((H,W),bool); neck[470:690,360:720]=True
neck&=(((r>150)&(gg>90))|((r>40)&(r<110)&(gg<70)&(b<60)))&(pb==0)   # Gemini's face, neck and hair -> collar black
out[neck]=(10,13,30)
# collar: a rounded dark hood collar up under the film's chin (its head moves; never a flat cut)
# collar: navy shoulders up under the film's chin; Gemini's black collar blob and its drawstrings become navy hoodie,
# the film then draws its own collar and drawstrings at the head (same as every other shot)
NAVY=(24,37,72)
cm=np.zeros((H,W),np.uint8); cv2.ellipse(cm,(540,610),(185,140),0,180,360,1,-1); cm=cm>0
zone=np.zeros((H,W),bool); zone[470:760,330:750]=True
o=out.astype(int); blk=(o.sum(2)<90); blob=cv2.morphologyEx(blk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8))>0
wht=(o.min(2)>200)&(np.abs(o[...,0]-o[...,2])<40)
wht=cv2.dilate(wht.astype(np.uint8),np.ones((11,11),np.uint8))>0
out[zone&(blob|wht)]=NAVY
out[cm&(np.arange(H)[:,None]<640)]=NAVY; alpha=np.maximum(alpha,cv2.GaussianBlur(cm.astype(np.float32),(0,0),1.0))
# Gemini heart: its pink fringe too
padm=(r>235)&(gg>195)&(b<190)
pinks=(r-gg>25)&(r>200)&~padm&(cv2.dilate(padm.astype(np.uint8),np.ones((9,9),np.uint8))>0)
pinks&=(pb==0)&(np.arange(H)[:,None]>700)
out[pinks]=(253,226,128)
rgba=np.dstack([out,(alpha*255).astype(np.uint8)])
Image.fromarray(rgba).save(f'plate_{key}.png')
# ---- hand overlay: polygon around hand + pencil, matted against the pad colour
hp=np.zeros((H,W),np.uint8); cv2.fillPoly(hp,[np.array(handpoly,np.int32)],1); cv2.line(hp,tuple(penline[0]),tuple(penline[1]),1,44)
padc=np.array([253,226,128],np.float32)
dist=np.sqrt(((out.astype(np.float32)-padc)**2).sum(2))
am=np.clip((dist-15)/25,0,1)
am*=hp
ob=out.astype(int); sk_=(ob[...,0]>215)&(ob[...,1]>170)&(ob[...,2]>120)&(ob[...,0]-ob[...,2]>25)
pn_=((ob[...,0]>210)&(ob[...,1]>140)&(ob[...,2]<110))|((ob[...,0]>200)&(ob[...,1]<150)&(ob[...,2]>90))|((np.abs(ob[...,0]-ob[...,2])<20)&(ob[...,0]>150)&(ob[...,0]<235))
am*=cv2.GaussianBlur((cv2.dilate((sk_|pn_).astype(np.uint8)*hp.astype(np.uint8),np.ones((11,11),np.uint8))>0).astype(np.float32),(0,0),1.0)   # hand and pencil only, never the sleeve
# drop anything that is part of the film's line colour (in case) and soft-limit
ha=np.dstack([out,(am*255*(alpha>0.5)).astype(np.uint8)])
Image.fromarray(ha).save(f'hand_{key}.png')
v=Image.new('RGB',(1080,1080),(255,0,255)); p=Image.fromarray(rgba); v.paste(p,(0,0),p); v.crop((60,560,940,1080)).save(f'view_plate_{key}.png')
v=Image.new('RGB',(1080,1080),(0,255,0)); p=Image.fromarray(ha); v.paste(p,(0,0),p); v.crop((60,560,940,1080)).save(f'view_hand_{key}.png')
