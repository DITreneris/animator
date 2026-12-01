"""FULL DISCLOSURE frames: python3 stage_b.py OUT --from A --to B"""
import sys, os, time, numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import look, timeline as T
rig=look.rig; H,W=rig.H,rig.W; yy,xx=rig.yy,rig.xx
TUBES=[np.array([(336,688),(358,702),(372,724),(378,748),(372,772),(363,792),(352,812),(340,832),(327,852),(318,872),(313,896),(312,925),(313,955),(312,975)],np.float32),
       np.array([(588,688),(568,700),(556,718),(552,742),(552,772),(558,805),(570,840),(582,872),(584,900),(579,930),(570,955),(560,978)],np.float32)]
def along(P,s):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=s*d[-1]
    return np.array([np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])])
KID=[((330.,640.),130.),((640.,640.),130.)]
def kidneys(img,k):
    if k<=1e-4: return img
    mx=xx.copy(); my=yy.copy()
    for (c,r) in KID:
        w=np.exp(-(((xx-c[0])**2+(yy-c[1])**2)/(r*r)))
        mx+=k*(xx-c[0])*w; my+=k*(yy-c[1])*w
    return cv2.remap(img,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def drips(img,c):
    lay=np.zeros((H,W),np.float32); hl=np.zeros((H,W),np.float32)
    for s in T.drip_pos(c):
        for P in TUBES:
            p=along(P,s); q=along(P,max(s-0.04,0)); v=p-q; ang=np.degrees(np.arctan2(v[1],v[0])) if np.hypot(*v)>0.1 else 90
            cv2.ellipse(lay,(int(p[0]),int(p[1])),(12,7),ang,0,360,1.0,-1,cv2.LINE_AA)
            cv2.circle(hl,(int(p[0]-2),int(p[1]-3)),2,1.0,-1,cv2.LINE_AA)
    if lay.max()==0: return img
    lay=rig.soft(lay,1.6); hl=rig.soft(hl,0.8)
    img=img*(1+0.9*lay[...,None]*np.array([0.9,0.45,-0.2],np.float32))+lay[...,None]*np.array([60,22,0],np.float32)
    return img+hl[...,None]*np.array([120,100,70],np.float32)
def master(c):
    img=rig.pose(lat=T.lat(c),brain=T.brain(c),bdx=T.bdx(c),bdy=T.bdy(c),hand=T.hand(c),rod=T.rod(c),crank=T.crank(c),
                 tap=T.tap(c),blad=T.blad(c),glow=T.glow(c),flow=T.flow(c),t=c/T.N)
    img=kidneys(img,T.kidney(c))
    img=drips(img,c)
    return np.clip(img*(1+T.light(c)),0,255)
if __name__=="__main__":
    a=sys.argv[1:]; OUT=a[0]; lo,hi=0,T.N
    if "--from" in a: i=a.index("--from"); lo=int(a[i+1]); hi=int(a[i+3])
    os.makedirs(OUT,exist_ok=True); t0=time.time()
    for c in range(lo,hi):
        f=look.frame(master(c),c/T.N)
        cv2.imwrite(f"{OUT}/f_{c:03d}.png",cv2.cvtColor(f,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1])
        if c%15==0: print("frame",c,round(time.time()-t0,1),flush=True)
