"""pamušta akis ir pleistras ant visų Jay bibliotekos veidų: iš vieno Gemini piešinio, registruota pagal ausines"""
N3=cv2.imread(O3+'gemini/DJ_Jay_pamusta_akis_v1.png'); _R=cv2.imread('bib/v2_04.png'); _H,_W=_R.shape[:2]
def _ora(a):
    h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=((h[...,0]>4)&(h[...,0]<13)&(h[...,1]>195)&(h[...,2]>195)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); i=1+np.argsort(-s[1:,4])[:2]; b=s[i]; b=b[np.argsort(b[:,0])]; return np.float32([[b[0,0],b[0,1]],[b[0,0],b[0,1]+b[0,3]],[b[1,0]+b[1,2],b[1,1]],[b[1,0]+b[1,2],b[1,1]+b[1,3]]])
_M=cv2.estimateAffinePartial2D(_ora(N3),_ora(_R))[0]; print('veido mastelis',_M)
W3=cv2.warpAffine(N3,_M,(_W,_H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
_h=cv2.cvtColor(N3,cv2.COLOR_BGR2HSV); _p=((_h[...,0]>125)&(_h[...,0]<172)&(_h[...,1]>50)).astype(np.uint8); _p[:, :690]=0; _p[:, 835:]=0; _p[:365]=0; _p[520:]=0
_c=max(cv2.findContours(cv2.morphologyEx(_p,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),0,2)[0],key=cv2.contourArea); _me=np.zeros(N3.shape[:2],np.uint8); cv2.fillPoly(_me,[cv2.convexHull(_c)],255)
_mp=np.zeros_like(_me); cv2.line(_mp,(554,551),(596,517),255,60,cv2.LINE_AA)
_q=(_mp/255.*(N3.min(2)>120)*.62)[...,None]; N3P=(N3*(1-_q)+np.float32([250,250,252])*_q).astype(np.uint8)
_mw=lambda m:cv2.warpAffine(m,_M,(_W,_H),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255
_u=_mw(_mp); _pl=(W3.min(2,keepdims=True)>120)*_u; W3=(W3*(1-_pl*.62)+np.float32([250,250,252])*_pl*.62).clip(0,255).astype(np.uint8)      # baltesnis: kremą fono valymas palaikytų siena
ME_=_mw(cv2.dilate(_me,np.ones((3,3),np.uint8))); MP_=_mw(_mp); print('akis',np.argwhere(ME_[...,0]>.5).min(0),np.argwhere(ME_[...,0]>.5).max(0))
def pamusk(b):
    if b.shape[:2]!=(_H,_W): b=cv2.resize(b,(_W,_H),interpolation=cv2.INTER_CUBIC)
    x=b.astype(np.float32); m=np.maximum(ME_,MP_); return (x*(1-m)+W3*m).clip(0,255).astype(np.uint8)
_e=(ME_[...,0]>.5).astype(np.uint8); _yy,_xx=np.where(_e); EB=(_xx.min(),_xx.max()+1,_yy.min(),_yy.max()+1)
_rg=((cv2.dilate(_e,np.ones((25,25),np.uint8))>0)&(_e==0)); _rg[:EB[2]+22]=False
_WF=W3.copy(); _WF[:,EB[0]-4:EB[1]+4]=W3[:,EB[0]-4:EB[1]+4][:,::-1]; _MF=ME_.copy(); _MF[:,EB[0]-4:EB[1]+4]=ME_[:,EB[0]-4:EB[1]+4][:,::-1]
def pamusk(b,fl=False):
    if b.shape[:2]!=(_H,_W): b=cv2.resize(b,(_W,_H),interpolation=cv2.INTER_CUBIC)
    r=(_rg&(b[...,:3].max(2)<190)|_rg&(b[...,:3].min(2)>215)).astype(np.uint8); b=cv2.inpaint(b[...,:3].copy(),cv2.dilate(r,np.ones((5,5),np.uint8))*_rg.astype(np.uint8),4,cv2.INPAINT_TELEA)
    x=b.astype(np.float32); W=W3.astype(np.float32); x=x*(1-MP_)+W*MP_; E_=_MF if fl else ME_; V_=_WF if fl else W3; return (x*(1-E_)+V_*E_).clip(0,255).astype(np.uint8)
_c3={}
def veidas3(f):                                                 # '!' – naujas Gemini veidas; kiti – biblioteka su pamušta akimi; '>' gale – akis žiūri į kitą pusę
    if f not in _c3:
        if f=='!': c=cv2.imread('bib/v2_04.png'); m=np.zeros(c.shape[:2],np.float32); m[:555]=1; m=cv2.GaussianBlur(m,(0,0),3)[...,None]; _c3[f]=W3
        else: g=isinstance(f,str) and f.endswith('>'); _c3[f]=pamusk(veidas_k(f[:-1] if g else f),g)
    return _c3[f]
JM.lenta.face=veidas3; JM.pozos.face=veidas3; lenta.face=veidas3
