import paths as PT
import sys,kit3
from board4 import *
C=PT.W+'cacheHD/'
hf=lambda l:l.astype(np.float32)
def sv(n,l):np.save(C+n,np.clip(l,0,1).astype(np.float16))
MO=(('line',8,0,0,0,0),('open',7,2.5,0,0,0),('open',7.5,5.5,0,0,0))
def j1():
    sv('stage',hf(stage()))
    for n,lk in dict(f=(0,0),r=(1.25,-.1),l=(-1.25,-.1),u=(.1,-1.25)).items():
        for m in range(3):b,o=body(540,(lk,lk),P=dict(COLD(),mouth=MO[m]));sv(f'w_{n}{m}',hf(b))
    b,_=body(540,((0,0),(0,0)),P=dict(COLD((-24,-21,4)),lids=(.12,.12)));sv('w_p0',hf(b))
    for n,lk in dict(l=(-1.0,0),u=(1.2,-.75)).items():
        P=dict(SIDE,brows=((-17,-17,1),(-17,-17,1)),mouth=MO[0]);a,al=sof(P,(lk,lk),0,(3,-4));r=rim(al,9)*al;a=a*(1-r*.55)+RIML*r*.55;sv(f's_{n}0',hf(np.dstack([a,al])))
    for i in range(8):
        x=-1.25+i*2.5/6;P=COLD((-19,-17,1));P['lids']=(.30,.30) if i<7 else (.93,.93)
        q,c,k=surf();s=8.6;x=min(x,1.25);sofia(k,270,520+272*s,s,P,((x,0),(x,0)));a,al=arr(q);im=dim(over(plum(.7),np.dstack([a,al])),al,(.62,.54,.74));im[:,-14:]=im[:,-15:-14];sv(f'ecu{i}',hf(im))
    r_=np.ones((1,1));
    for i,la in enumerate((.70,.87,1.0)):kit3.LA=la;sv(f'band_rob{i}',hf(lay(robot(),1.05,560,800,430,1560)))
def j2():
    kit3.EXK=0.
    for f in range(44,84):
        l=lay(key(cv2.imread(V+f'g1/{f+1:03d}.png'),inner=18),1.755,205/540*720,498/960*1280,398,880);sv(f'g1_{f}',hf(l))
def j3():
    kit3.EXK=0.
    k2=lambda f:key(cv2.imread(V+f'g2/{f+1:03d}.png'),inner=18)
    for f in range(24,46):sv(f'g2b_{f}',hf(lay(k2(f+120),1.5,0,0,0,60)))
    for f in range(130,166):sv(f'g2s_{f}',hf(shade(lay(k2(f),1.0,235,1150,640,1690),(.92,.86,.96))))
globals()['j'+sys.argv[1]]()
