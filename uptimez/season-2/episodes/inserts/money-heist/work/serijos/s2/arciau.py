"""trial: the camera rides with the lift (1.69x) instead of standing still"""
import sys; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s2")
from build import *; import build as S
keep=S.say
def near(f,cy,t,x,y,w,h,tip,size,base=None):
    S.say=lambda im,*a,**k: im; im=f().astype(np.float32); S.say=keep; W=640; H=W*16/9; y0=max(0,cy-H*.52); k=1080/W; c=cv2.resize(im[int(y0*Z):int((y0+H)*Z),395*Z:1035*Z],(OW,OH),interpolation=cv2.INTER_CUBIC).clip(0,255)
    p=lambda q:((q[0]-395)*k,(q[1]-y0)*k); T=p(tip); B=(min(max(T[0],x+60),x+w-60),y+h) if T[1]>y+h else (min(max(T[0],x+60),x+w-60),y) if T[1]<y else (x+w,y+h/2); return keep(c,t,x,y,w,h,T,size,B)
c=lambda j: RY[j]+WH/2
G=[("01",near(s01,c(0),"Guard this.",300,760,560,190,(852,384),100)),("04",near(s04,c(3),"Shh!",60,560,360,200,(506,866),120)),("05",near(s05,c(2),"Not impressed.",30,560,600,180,(492,652),84)),("06",near(s06,c(1),"Vote Cain!",330,1090,540,190,(742,575),96)),("07",near(s07,c(0),"Zero results.",30,760,560,180,(CX[2]+30,b_(0)-64),88))]
r=lambda q:cv2.resize(q,(400,711),interpolation=cv2.INTER_AREA)
A=[];B=[]
for n,im in G: q=cv2.resize(im.clip(0,255).astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA); cv2.imwrite(ME+"st/%s_arti.png"%n,q); B.append(r(q)); A.append(r(cv2.imread(ME+"st/%s.png"%n)))
g=np.full((711,8,3),255,np.uint8); row=lambda L:np.hstack([v for q in L for v in(q,g)])
def lab(t,w): i=np.full((56,w,3),255,np.uint8); cv2.putText(i,t,(12,40),0,1.1,(20,20,20),2,cv2.LINE_AA); return i
a,b=row(A),row(B); cv2.imwrite(ME+"Kamera_A_B.png",np.vstack([lab("A  kamera stovi",a.shape[1]),a,lab("B  kamera vaziuoja su liftu",a.shape[1]),b]))
