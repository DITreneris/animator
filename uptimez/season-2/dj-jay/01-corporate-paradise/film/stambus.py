# Gemini v5 (paperwork): veido vidus ir galvos judesys ant mūsų Jay, stambus planas 9:16
KC=(156,697,2.8); V5=kadrai('local/gv/v5.mp4'); SH=_f0('v1_02')
FP=[(170,284),(196,256),(240,250),(290,246),(306,238),(330,231),(396,232),(418,252),(424,300),(424,372),(362,520),(222,520),(166,400)]
_sf=cv2.SIFT_create(4000)
def _det(im,m=None): return _sf.detectAndCompute(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),m)
def _fit(a,b,th=3):
    q=[x for x,y in cv2.BFMatcher().knnMatch(a[1],b[1],k=2) if x.distance<.75*y.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([a[0][x.queryIdx].pt for x in q]),np.float32([b[0][x.trainIdx].pt for x in q]),ransacReprojThreshold=th); return np.vstack([M,[0,0,1]]),int(inl.sum())
G0,_n0=_fit(_det(SH),_det(V5[0]))                               # veido lapas -> klipo 0 kadras
_hm=np.zeros(V5[0].shape[:2],np.uint8); _hm[0:470,130:940]=255; _hm[240:395,350:750]=0; _k0=_det(V5[0],_hm)   # galva be akių
_T={}
def judesys(i):
    if i not in _T: _T[i]=_fit(_k0,_det(V5[i])) if i else (np.eye(3),999)
    return _T[i]
def stambus(i,cl):
    H_,n=judesys(i); x0,y0,z=KC; r=headm(bgcut(SH)); cx,ch=(335-x0)*z,(1172-y0)*z
    L,M=warp(r,150/(168*KSR/1.051)*z,cx,ch,ax=288*KSR/r.shape[1],ay=537*KSR/r.shape[0]); M=np.vstack([M[:2],[0,0,1]])
    W=M@np.linalg.inv(G0); D=W@H_@np.linalg.inv(W)              # galvos poslinkis filmo kadre
    im=V5[i].astype(np.float32); ref=cv2.warpAffine(V5[0],np.linalg.inv(G0)[:2],(SH.shape[1],SH.shape[0])); s_a=ref[int(470*KSR):int(500*KSR),int(280*KSR):int(300*KSR)].reshape(-1,3); s_b=SH[int(470*KSR):int(500*KSR),int(280*KSR):int(300*KSR)].reshape(-1,3); im=(im+(np.median(s_b,0)-np.median(s_a,0))).clip(0,255)
    m=np.zeros((SH.shape[0]*3,SH.shape[1]*3),np.uint8); cv2.fillPoly(m,[np.int32(np.array(FP)*KSR*3)],255); m=cv2.warpAffine(m,(D@M@np.diag([1/3,1/3,1]))[:2],(1080,1920),flags=cv2.INTER_AREA); m=cv2.GaussianBlur(m,(0,0),3).astype(np.float32)[...,None]/255
    rp=r.astype(np.float32); rp[...,:3]*=rp[...,3:]/255; L=cv2.warpAffine(rp,(D@M)[:2],(1080,1920),flags=cv2.INTER_CUBIC); g=cv2.warpAffine(im,W[:2],(1080,1920),flags=cv2.INTER_CUBIC)
    L[...,:3]=L[...,:3]*(1-m)+g*m; L=L.clip(0,255).astype(np.uint8)
    def j_(f,cx_,chin,wave=False,z=1):
        B=warp(jay_fig.body(),.557*1.04*z,cx_,chin,ax=830*jay_fig.KL/1728,ay=905*jay_fig.KL/2304)[0]; return merge(B,L)
    o=lenta.jay; lenta.jay=j_
    try: return med('v1_02',cl=cl,K=KC)
    finally: lenta.jay=o
SK=[19]*3+list(range(53,65))+[64]*4+list(range(80,91))+[90]*3
