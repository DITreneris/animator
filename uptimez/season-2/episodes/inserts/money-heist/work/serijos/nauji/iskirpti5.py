"""Gemini, 2 Jan 2027, 10:08: the seated shrug and Cain pulling the thief by the wrist (3 poses). Cain's trousers in poses 1 and 2 recoloured to his canon: picture-left leg blue, right leg red."""
import cv2,numpy as np,iskirpti as I0
I0.key("filipe_guzteli",110,False)
i=cv2.imread("src/cain_tempia_lapas.jpg"); H,W=i.shape[:2]; print(W,H); s=W/2576
def legs(P,to):
    """hue swap inside polygon P: only saturated suit colour; outline and shade stay"""
    global i
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(x*s,y*s) for x,y in P])],1); h=i.astype(np.float32)
    b,g,r=h[...,0],h[...,1],h[...,2]; red=(r-b>50)&(g<r*.55); blue=(b-r>50)&(g<b*.85); q=(red if to=="blue" else blue)&(m>0)
    v=h.max(2); B=np.array([175,98,45.])/175; Rr=np.array([50,55,222.])/222; c=(B*v[...,None]*.80 if to=="blue" else Rr*np.minimum(v*1.25,230)[...,None])
    a=cv2.GaussianBlur(q.astype(np.float32),(0,0),.7)[...,None]; i=(h*(1-a)+c*a).clip(0,255).astype(np.uint8)
legs([(60,855),(178,852),(300,850),(262,905),(225,985),(185,1060),(160,1110),(60,1112)],"blue")
legs([(268,890),(300,820),(380,862),(420,1000),(400,1110),(300,1110),(310,990)],"red")
legs([(1125,985),(1180,930),(1215,860),(1180,950),(1275,1070),(1215,1095),(1122,1000)],"red")
for n,(a,b) in enumerate(((0,860),(862,1790),(1792,2576)),1):
    cv2.imwrite("src/_t%d.png"%n,i[:,int(a*s):int(b*s)])
    import shutil; cv2.imwrite("src/cain_tempia_%d.jpg"%n,i[:,int(a*s):int(b*s)],[1,98]); I0.key("cain_tempia_%d"%n,110,False)
for n in ("filipe_guzteli","cain_tempia_1","cain_tempia_2","cain_tempia_3"):       # magenta left in narrow gaps (fingers, between the legs); his purple tie is darker and stays
    o=cv2.imread(n+".png",-1); f=o.astype(np.float32); m=(np.minimum(f[...,0],f[...,2])-f[...,1]>95)&(np.abs(f[...,0]-f[...,2])<70)&(f[...,2]>150); g=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7); o[...,3]=(o[...,3]*(1-g)).astype(np.uint8); cv2.imwrite(n+".png",o); print(n,int(m.sum()))
