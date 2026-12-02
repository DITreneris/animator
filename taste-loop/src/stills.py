"""SWEET TOOTH stills: frame 0 (the crowning) and the rest pose, full size and at phone width.  python3 src/stills.py"""
import os, sys, numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import look as L
A=L.A; PL=L.PL; H,W=L.H,L.W; yy,xx=L.yy,L.xx
CROWN=A['CROWN']; ROD=A['ROD']; CROWNED=A['CROWNED']; CZ=A['CZ']; CURL=A['CURL']; TZ=A['TZ']
ROD_X=566
def crown_hanging(img,dy):
    """the crown on its rod, dy px below its rest; the inner rod is the master's rod stretched from the sleeve"""
    y0=404; y1=470+int(round(dy)); strip=PL[404:470,ROD_X-5:ROD_X+6]
    rod=cv2.resize(strip,(strip.shape[1],max(y1-y0,2)),interpolation=cv2.INTER_LINEAR)
    m=np.zeros((H,W),np.float32); m[y0:y1,ROD_X-5:ROD_X+6]=1; c=img.copy(); c[y0:y1,ROD_X-5:ROD_X+6]=rod
    img=L.over(img,c,L.soft(m,0.6))
    M=np.float32([[1,0,0],[0,1,dy]]); return L.over(img,L.warp(PL,M),L.warp(L.soft(CROWN,0.8),M,cv2.INTER_LINEAR))
# the crowned brain's pink (picture 8), for the glow
BRAIN8=((CROWNED[...,0]>140)&(CROWNED[...,0]-CROWNED[...,2]>40)).astype(np.float32)*L.rect(405,520,660,760)
BRAIN8=L.soft(cv2.morphologyEx(BRAIN8.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),2)
def crowned(img,glow):
    img=L.over(img,CROWNED,CZ)
    warm=np.array([0.16,0.07,-0.06],np.float32)*glow
    img=img*(1+BRAIN8[...,None]*warm)
    halo=L.soft(BRAIN8,26)*glow*0.22
    return img+halo[...,None]*np.array([255,196,110],np.float32)*(1-BRAIN8[...,None])
def frame0():
    img=L.UNDER.copy()
    img=L.over(img,CURL,TZ)                         # the lick: edit C's tongue, curled, with the crystal
    img=L.bowl(img)
    img=crowned(img,1.0)
    img,ring=L.lever(img,7.0)                       # the tongue's weight is off the plate: the ring lifts
    img=L.thread(img,ring,slack=16)
    img=L.spoon(img,7.0,full=False)                 # the spoon, empty, resting where it gave the crystal
    return L.finish(img)
def rest():
    img=L.UNDER.copy()
    img=L.bowl(img)
    img=crown_hanging(img,0)
    img,ring=L.lever(img,0.0)
    img=L.thread(img,ring,slack=0)
    img=L.spoon(img,0.0,full=True)
    return L.finish(img)
if __name__=="__main__":
    os.makedirs('build/stills',exist_ok=True)
    for name,f in (('f0_crowning',frame0),('rest',rest)):
        im=f(); cv2.imwrite(f'build/stills/{name}_1080.png',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
        cv2.imwrite(f'build/stills/{name}_270.png',cv2.cvtColor(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
    print('title box',L.TBOX)
