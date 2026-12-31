"""Dad klipas be peršokančios šluostės: padėkliukas po ginklu guli nuo pradžios, šluostė lieka rankoje. python3 skuduras.py -> kt/%04d.png"""
import os,cv2,numpy as np; os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("out/kt",exist_ok=True)
X0,Y0,S=420,440,1.5; P=lambda q,o=(0,0):np.int32([[(X0+(x+o[0])/S)*16,(Y0+(y+o[1])/S)*16] for x,y in q])
rd=lambda i:cv2.imread(f'out/kg/{i:04d}.png'); INK=(18,16,28)
F0=rd(60); DESK=np.repeat(np.median(rd(1)[600:720,60:300],1)[:,None],1280,1)      # švarus stalas, eilutė po eilutės
def sm(q,n=8):                                                     # užapvalinta kreivė per taškus
    q=np.float64(q); o=[]
    for k in range(len(q)):
        a,b,c=q[k-1],q[k],q[(k+1)%len(q)]; u,v=b+(a-b)*.28,b+(c-b)*.28
        for t in np.linspace(0,1,n): o.append((1-t)**2*u+2*t*(1-t)*b+t*t*v)
    return o
def draw(im,q,lines=(),o=(0,0),col=(244,246,247)):                 # 4x glotninimas
    k=3; m=np.zeros((720*k,1280*k),np.uint8); l=m.copy(); p=(P(q,o)*k)[:,None]; cv2.fillPoly(m,[p],255,shift=4); cv2.polylines(l,[p],True,255,int(3.4*k),shift=4,lineType=cv2.LINE_AA)
    for z in lines: cv2.polylines(l,[(P(z,o)*k)[:,None]],False,255,int(2.2*k),shift=4,lineType=cv2.LINE_AA)
    m=np.maximum(m,l); f=lambda a:cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA)[...,None]/255.; m,l=f(m),f(l); c=np.float32(col)*(1-l)+np.float32(INK)*l; return c,m
R2=rd(200)
MQ=sm([(118,362),(208,263),(452,263),(452,280),(378,386),(350,393),(122,374)],5); ML=[[(126,350),(240,358),(345,372),(362,369),(361,360)],[(372,352),(440,276)]]
mc,mm=draw(None,MQ,ML)
def mat(im,i=0):                                                       # padėkliukas ant stalo, viskas, kas ant stalo, lieka viršuje
    r=im[600:720].astype(np.float32); d=DESK.astype(np.float32); k=(r*d).sum(2)/(d*d).sum(2); e=np.abs(r-d*k[...,None]).max(2); fg=((e>26)|(k<.45)|(k>1.5)).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); fg[:17]=1
    if i>112: fg[19:60,495:535]=0
    w=np.zeros((720,1280),np.float32); w[600:720]=1-cv2.GaussianBlur(cv2.dilate(fg,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7); w=w[...,None]*mm; return im*(1-w)+mc*w
RG=[(-168,48),(-140,18),(40,10),(98,88),(78,120),(22,104),(-48,128),(-92,92)]
def ring(im):                                                      # akmuo ant žiedo
    b=im[440:700,760:900].astype(int); m=((b[...,2]>190)&(b[...,1]<70)&(b[...,0]<70)).astype(np.uint8); n,l,s,c=cv2.connectedComponentsWithStats(m); k=1+np.argmax(s[1:,4]); return (c[k][0]+760-X0)*S,(c[k][1]+440-Y0)*S
def rag(im,fl):
    x,y=ring(im); q=sm([(a*(1+.06*fl),b*(1-.12*fl)) for a,b in RG],6); c,m=draw(None,q,[[(-120,58),(-85,78),(-52,86)],[(36,78),(58,98)]],(x,y))
    h=cv2.cvtColor(im.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); B=im.astype(int); H=((h[...,0]>5)&(h[...,0]<17)&(h[...,1]>45)&(h[...,1]<125)&(h[...,2]>190)).astype(np.uint8); H[:, :int(X0+430/S)]=0
    H=cv2.morphologyEx(H,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13))); rx,ry=int(X0+x/S),int(Y0+y/S); cv2.circle(H,(rx,ry),15,1,-1); n,l=cv2.connectedComponents(H); H=(l==l[ry,rx]).astype(np.uint8); H[:, :rx-105//1]=0; c_,_=cv2.findContours(H,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(H,c_,-1,1,-1); H=cv2.dilate(H,cv2.getStructuringElement(2,(7,7)))
    g=((B.max(2)-B.min(2)<22)&(B.min(2)>70)&(B.max(2)<222)).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(g); g=np.isin(l,[j for j in range(1,n) if s[j,4]>150]).astype(np.uint8); g=cv2.dilate(g,cv2.getStructuringElement(2,(9,9)))
    w=(1-cv2.GaussianBlur(np.maximum(H,g).astype(np.float32),(0,0),.7))[...,None]*m; return im*(1-w)+c*w
def fix(i):
    im=rd(i).astype(np.float32)
    if i<=118: im=mat(im,i)
    else: im=rag(im,min(1,max(0,(i-126)/12)))
    return im.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    for i in range(1,241): cv2.imwrite(f'out/kt/{i:04d}.png',fix(i))
    T=[60,112,117,123,125,128,130,133,137,140,143,200]
    a=[cv2.resize(cv2.imread(f'out/kt/{i:04d}.png')[440:715,420:960],(810,412)) for i in T]
    for x,i in zip(a,T): cv2.putText(x,str(i),(5,30),0,1,(255,255,255),2)
    cv2.imwrite('out/w6.png',np.vstack([np.hstack(a[k:k+3]) for k in range(0,12,3)]))
