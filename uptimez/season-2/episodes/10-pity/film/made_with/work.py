import numpy as np, cv2
car=cv2.imread('car.png'); don=cv2.imread('don.png')
def key(im):
    b,g,r=[im[...,i].astype(float) for i in range(3)]
    a=np.clip(1-(g-np.maximum(r,b)-20)/120,0,1)
    out=im.astype(float).copy(); out[...,1]=np.where(a<1,np.minimum(g,np.maximum(r,b)),g)
    return out,a
# 1. the dent in the boot lid, painted on the car (rough guide)
c=car.copy(); G=(0,255,0); K=(18,8,40)
def curve(p,n=60):
    p=np.array(p,float); t=np.linspace(0,1,n)[:,None]
    return ((1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3])
P0=(318,706); P1=(570,672)
L=curve([P0,(365,700),(372,752),(430,750)]); R=curve([(430,750),(490,747),(505,681),P1])
dip=np.vstack([L,R]); poly=np.vstack([dip,[(570,640),(318,660)]]).astype(np.int32)
cv2.fillPoly(c,[poly],G,cv2.LINE_AA)
shade=np.vstack([dip,(dip+np.array([0,20]))[::-1]]).astype(np.int32); cv2.fillPoly(c,[shade],(34,10,165),cv2.LINE_AA)
cv2.polylines(c,[dip.astype(np.int32)],False,K,7,cv2.LINE_AA)
for p in [((352,735),(334,768),(346,800)),((520,716),(548,742),(541,772)),((585,690),(612,716),(604,742))]:
    cv2.polylines(c,[np.array(p,np.int32)],False,(38,8,150),6,cv2.LINE_AA)
# 2. the cardboard: stiff, white edge, brown side, behind the driver and the car
d,a=key(don); cable=np.zeros(a.shape,bool)
m=(a>.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((13,13))))
k=1+np.argmax(st[1:,4]); body=cv2.dilate((lab==k).astype(np.uint8),np.ones((17,17)))&m
# keep curl and headset: everything above y 420 near the head
keep=m.copy(); keep[420:]=body[420:]; a=a*keep
# clean shirt: red spots to white
hsv=cv2.cvtColor(d.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); reg=np.zeros(m.shape,bool); reg[560:760,860:1040]=True
red=reg&((hsv[...,0]<8)|(hsv[...,0]>172))&(hsv[...,1]>150)&(hsv[...,2]>120); red=cv2.dilate(red.astype(np.uint8),np.ones((9,9)))>0; d[red&reg]=(250,250,250)
# the same grin as the driver's
mk=np.zeros(m.shape,np.uint8); cv2.ellipse(mk,(965,351),(25,26),0,0,360,1,-1); d[mk>0]=d[330,1020]
src=car.astype(float); w=np.zeros(m.shape,np.float32); cv2.rectangle(w,(960,384),(1040,434),1,-1); w=cv2.GaussianBlur(w,(0,0),1.5)
T=np.float32([[1,0,959-996],[0,1,353-408]]); sm=cv2.warpAffine(src,T,(1920,1080)); wm=cv2.warpAffine(w,T,(1920,1080))[...,None]
d=d*(1-wm)+sm*wm
e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29)); edge=cv2.GaussianBlur(cv2.dilate((a>.5).astype(np.uint8),e).astype(float),(0,0),1.2)
edge=cv2.morphologyEx(edge,cv2.MORPH_CLOSE,np.ones((31,31)))
side=np.zeros_like(edge)
for s in range(0,13): side=np.maximum(side,np.roll(edge,s,1))
lay=np.zeros_like(d); al=side.copy(); lay[:]=(62,104,150)
line=np.clip(cv2.dilate(side,np.ones((5,5)))-0,0,1); 
base=np.zeros_like(d); base[:]=K
def over(b,ba,f,fa): 
    o=fa+ba*(1-fa); return (f*fa[...,None]+b*(ba*(1-fa))[...,None])/np.maximum(o,1e-6)[...,None],o
r,ra=over(base,line,lay,side); w=np.zeros_like(d); w[:]=(245,248,250); r,ra=over(r,ra,w,edge); r,ra=over(r,ra,d,a)
np.save('card.npy',np.dstack([r,ra*255]).astype(np.float32))
S=.86; M=np.float32([[S,0,0],[0,S,0]]); ang=4
# head centre of the sheet Don (960+..): put at x 1275, feet inside the car
hx,hy=905+ (0),270
cx,cy=1292,252
Rm=cv2.getRotationMatrix2D((hx,hy),-ang,S); Rm[:,2]+=[cx-hx,cy-hy]
card=cv2.warpAffine(r,Rm,(1920,1080),flags=cv2.INTER_AREA); ca=cv2.warpAffine(ra,Rm,(1920,1080))
f,fa=key(c)
# legs of the cardboard must not show under the car
carmask=fa.copy(); ca[650:]=0
g=np.zeros_like(d); g[:]=G; out,_=over(g,np.ones(a.shape),card,ca); out,_=over(out,np.ones(a.shape),f,fa)
cv2.imwrite('E10_Gemini_automobilis.png',out.clip(0,255).astype(np.uint8))
