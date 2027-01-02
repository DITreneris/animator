"""Cain's wig in the handshake clip (s2/rankos/k_024 ... k_060): the library wig, whole, over his thin hair, in every picture. The drawings: Debate library, turn_08 (three quarters, turned round) and turn_04 (front), the wig cut out along its own line.
   wigged(n) -> the clip's picture n (BGRA float, premultiplied) with the big wig. The head is followed from picture to picture by its own lines (rigid: shift and tilt only)."""
import cv2,numpy as np
CG="/home/claude/ag/heist/namas/B/src/the-blueprint__rough_work__pic_hands__cain_gemini__debate_v1__"; RK="/home/claude/ag/heist/serijos/s2/rankos/k_%03d.png"
def rd(f): a=cv2.imread(f,-1).astype(np.float32); a[...,3]/=255; a[...,:3]*=a[...,3:]; return a
def pm(sh,P,s=.7): m=np.zeros(sh[:2],np.float32); cv2.fillPoly(m,[np.int32(np.round(np.float32(P)*16))],1.,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),s) if s else m
W={}
def wig(k):
    if k not in W:
        if k=="side": p=rd(CG+"turn_08.png")[:,::-1].copy(); P=SIDE
        else: p=rd(CG+"turn_04.png"); P=FRONT
        m=pm(p.shape,P)[...,None]; W[k]=p*m
    return W[k]
SIDE=[(240,40),(480,40),(480,165),(404,160),(401.6,157),(398,146),(394.5,139.4),(388,142),(377,145.5),(367,143.4),(360,138.4),(345,139.6),(326,144.6),(315,152.6),(316.6,158.6),(323.6,165),(324.6,174),(318,186),(315.6,197),(316,214.6),(310,214.8),(305,205),(298,194.5),(288,190),(278,192),(270,200),(240,200)]
FRONT=[(232,50),(445,50),(445,146),(389,142),(388,160),(384,185),(373,190),(371,178),(367,165),(369,151),(365,142),(345,136),(320,134),(296,136.5),(275,143.5),(265,150),(265,156),(267.5,163),(264.5,175),(263,187),(256,184),(250,181),(244,183),(232,180)]
# the clip's own hair, in the picture the head was measured in
HAIR={"side":[(372,40),(500,40),(500,112),(494,126),(488.6,120),(485.4,107.5),(478,105.5),(470,107),(462,105.5),(450,99.5),(438,98.5),(427,101),(422.5,107),(424,114),(429.5,123),(426,132),(421.6,143),(420,156),(411,155.6),(407,146),(402,138.5),(396,135),(389,138),(384,146),(372,146)],"front":[(280,30),(410,30),(410,110),(402,124),(396,122),(391,127),(388,141),(384,139),(383.5,126),(379.5,112),(383.5,100),(379.5,86),(376,82),(365,85.5),(352,88.5),(340,86.5),(328,81.5),(319,84),(312.5,92),(315,106),(311,118),(310,139),(306,139),(303,126),(297,122),(291,126),(280,120)]}
REF={"side":28,"front":59}; AFF={"side":(.77,0.,(312,213),(413,154)),"front":(.75,0.,(319,180),(348.5,132))}
HEAD={"side":(372,50,500,215),"front":(300,30,460,215)}; SKIN={"side":[(409,104),(450,90),(479,92),(483,108),(486,121),(430,160),(409,158)],"front":[(306,142),(306,80),(390,80),(390,142)]}
def kind(n): return "side" if n<58 else "front"
_r={}
def _pair(a,n):
    """the face of picture a found again in picture n: shift and tilt"""
    g=lambda q:cv2.GaussianBlur((lambda a:(a[...,:3]+np.float32((90,150,90))*(1-a[...,3:])).mean(2))(rd(RK%q)),(0,0),1.).astype(np.float32); A,B=g(a),g(n); x0,y0,x1,y1=335,45,455,190
    R=cv2.matchTemplate(B[:260,250:560],A[y0:y1,x0:x1],cv2.TM_CCOEFF_NORMED); _,v,_,(mx,my)=cv2.minMaxLoc(R); m=np.zeros(A.shape,np.uint8); m[y0:y1,x0:x1]=255; cc,M=cv2.findTransformECC(A,B,np.float32([[1,0,mx+250-x0],[0,1,my-y0]]),cv2.MOTION_EUCLIDEAN,(3,200,1e-6),m,5); _r["q%d"%n]=(float(v),float(cc)); return M
def track(n):
    """2x3: the reference head's coordinates -> picture n's"""
    if n in _r: return _r[n]
    k=kind(n); r=REF[k]
    if 54<n<58:                                              # he looks up as in picture 24: followed from there
        M=np.vstack([_pair(24,n),(0,0,1)])@np.vstack([track(24),(0,0,1)]); _r[n]=np.float32(M[:2]); return _r[n]
    if n==r: M=np.float32([[1,0,0],[0,1,0]])
    else:
        g=lambda q:cv2.GaussianBlur((lambda a:(a[...,:3]+np.float32((90,150,90))*(1-a[...,3:])).mean(2))(rd(RK%q)),(0,0),1.).astype(np.float32); A,B=g(r),g(n); x0,y0,x1,y1=HEAD[k]; T=A[y0:y1,x0:x1]
        R=cv2.matchTemplate(B[:260,250:560],T,cv2.TM_CCOEFF_NORMED); _,v,_,(mx,my)=cv2.minMaxLoc(R); M=np.float32([[1,0,mx+250-x0],[0,1,my-y0]]); m=np.zeros(A.shape,np.uint8); m[y0:y1,x0:x1]=255
        cc,M=cv2.findTransformECC(A,B,M,cv2.MOTION_EUCLIDEAN,(3,200,1e-6),m,5); _r["q%d"%n]=(float(v),float(cc))
    _r[n]=M; return M
def wigged(n,cut=None):
    """cut: only Cain, everything right of this column of the clip (Filipe) is left out; the wig itself is never cut"""
    p=rd(RK%n).copy(); p[:,cut or 1024:]=0; k=kind(n); M=track(n); h,w=p.shape[:2]; X=lambda P:[(M@np.float32((x,y,1))).tolist() for x,y in P]
    m=pm(p.shape,X(HAIR[k]))[...,None]; sk=pm(p.shape,X(SKIN[k]),0)[...,None]; c=np.median(p[tuple(np.int32((M@np.float32((455,112,1)) if k=="side" else M@np.float32((378,105,1)))[::-1])[:,None]+np.mgrid[-4:5,-4:5].reshape(2,-1))],0)
    p=p*(1-m)+np.float32((c[0],c[1],c[2],1))*m*sk
    s,r,a,b=AFF[k]; b=(b[0],b[1]+5) if 54<n<58 else b           # there he stands straight: under the top of his window, outline and all
    A=np.vstack([cv2.getRotationMatrix2D(a,r,s),(0,0,1)]); A[0,2]+=b[0]-a[0]; A[1,2]+=b[1]-a[1]; q=cv2.warpAffine(wig(k),(np.vstack([M,(0,0,1)])@A)[:2],(w,h),flags=cv2.INTER_AREA); return (p*(1-q[...,3:])+q).astype(np.float32)
