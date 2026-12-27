# F3 (Gemini, 3 piešiniai, sutampa taškas į tašką): suima prijuostės kraštą, pakelia, išskleidžia. Akių erdvė P -> F3: 1.1176, (-291, 262)
PJK,PJX,PJY=1.1176,-291.,262.
def _f3():
    a=[cv2.imread(J2+'gemini/'+n) for n in ('6bef540b-image.jpg','38252ff6-image.jpg','2ce269b6-image.jpg')]; a=[cv2.resize(x,(1449,2576),interpolation=cv2.INTER_AREA) if x.shape[1]!=1449 else x for x in a]
    m=np.zeros((2576,1449),np.uint8); cv2.fillPoly(m,[np.int32([(425,1046),(885,1046),(905,1200),(840,1370),(650,1412),(460,1370),(400,1200)])],255); m=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.   # veidas visose toks pat kaip antroje: mieli antakiai
    for i in(0,2): a[i]=(a[i]*(1-m)+a[1]*m).astype(np.uint8)
    q=np.zeros((2576,1449),np.uint8); cv2.circle(q,(726,1806),56,255,-1); q[1849:]=0; q=cv2.GaussianBlur(q,(0,0),1.5)[...,None]/255.; a[2]=(a[2]*(1-q)+np.roll(a[2],135,1)*q).astype(np.uint8)       # raudonos gėlytės kitose dviejose nėra
    return a
PJ3=_f3(); PJA=[bgcut(x,13)[...,3] for x in PJ3]; _c3=lambda q:cv2.warpAffine(q,np.float32([[PJK,0,PJX],[0,PJK,PJY]]),(1449,2576))
def _kau(fn,b=3): m=np.zeros((2576,1449),np.uint8); fn(m); return cv2.GaussianBlur(m,(0,0),b)[...,None]/255.
AKM=_kau(lambda m:cv2.fillPoly(m,[np.int32([(428,1098),(880,1098),(885,1200),(840,1262),(460,1262),(412,1200)])],255))
def _bur(m): cv2.ellipse(m,(650,1347),(128,64),0,0,360,255,-1); m[:1304]=0
BUM=_kau(_bur)
def _be(x):                                                      # oda be šypsenos, nosis lieka
    m=np.zeros((2576,1449),np.uint8); m[1278:1376,520:780]=255; m[:1306,606:694]=0; return cv2.GaussianBlur(cv2.inpaint(x,m,5,cv2.INPAINT_TELEA),(0,0),5),cv2.GaussianBlur(m,(0,0),2)[...,None]/255.
def flo3(i,e=None,m='M'):
    k=('f3',i,e,m)
    if k not in _ff:
        x=PJ3[i].astype(np.float32)
        if e: w=AKM; x=x*(1-w)+_c3(EYE[e].astype(np.float32))*w
        if m!='M': c_,h_=_be(PJ3[i]); x=x*(1-h_)+c_*h_; w=BUM; x=x*(1-w)+_c3(MOU[m].astype(np.float32))*w
        _ff[k]=warp(np.dstack([x.clip(0,255).astype(np.uint8),PJA[i]]),S/PJK,FX+92,FY,ax=(ax*PJK+PJX)/1449,ay=(ay*PJK+PJY)/2576)[0]
    return _ff[k]
