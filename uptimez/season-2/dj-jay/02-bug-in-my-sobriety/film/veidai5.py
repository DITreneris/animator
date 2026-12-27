# Floros vaidyba v3: pusinės akys, akys į žirkles, antakis, širdelė iš rankų; studijoje jos veidas keičiasi
def pus(a,b,x=840): m=1/(1+np.exp((np.arange(PW)-x)/3.))[None,:,None]; return EYE[a]*m+EYE[b]*(1-m)
_l=EYE['lai'].copy(); _l[872:940,770:915]=cv2.GaussianBlur(np.broadcast_to(_l[866:868,770:915].mean((0,1)),(68,145,3)).astype(np.float32),(0,0),2); EYE['lai']=_l
for k_ in [q for q in _ff if isinstance(q,tuple) and 'lai' in q]: _ff.pop(k_)
EYE['viena']=pus('lai','wid'); EYE['zem']=akys(-6,22); EYE['tusz']=akys(-6,22,13,15); EYE['ant']=pus('pav','tus')
P16=None
def poza16():
    a=cv2.imread(LIB+'bodies_v2/flora_09-16.jpg'); H,W=a.shape[0]/2,a.shape[1]/4; c=a[int(H)+6:int(2*H)-4,int(3*W)+6:int(4*W)-4].copy(); c[:75,:75]=c[90,90]
    b=bgcut(cv2.resize(c,(PW,PH),interpolation=cv2.INTER_CUBIC),16); b[:14]=0;b[-14:]=0;b[:,:14]=0;b[:,-14:]=0; return b
P16=poza16(); _r16=cv2.matchTemplate(g(P16)[300:760,350:1350],g(P8)[380+DY:680+DY,540+DX:1140+DX],cv2.TM_CCOEFF_NORMED); _,mv16,_,ml16=cv2.minMaxLoc(_r16); D16=(350+ml16[0]-540,300+ml16[1]-380); print('16 poza sutampa',round(mv16,3),D16)
def flo16(lai=True):
    k=('p16',lai)
    if k not in _ff:
        L=P16.copy()
        if lai: sh=lambda q:cv2.warpAffine(q,np.float32([[1,0,D16[0]],[0,1,D16[1]]]),(PW,PH)); m=sh(MA[...,0])[...,None]; L[...,:3]=(L[...,:3]*(1-m)+sh(EYE['lai'])*m).clip(0,255).astype(np.uint8)
        _ff[k]=warp(L,S,FX+30,FY,ax=(ax+D16[0])/PW,ay=(ay+D16[1])/PH)[0]
    return _ff[k]
MA2=P8g(_sh(MA[...,0]))[...,None]
def fl5(uz,e=None,m='M'):                                        # studijos Flora su kitom akim (piešinys apverstas, tad apsiverčia ir žvilgsnis)
    k=('F5',uz,e,m)
    if k not in _st:
        f,r=flora2(uz); f=f.copy(); f3=f[...,:3].astype(np.float32)
        if e: f3=f3*(1-MA2)+P8g(_sh(EYE[e].astype(np.float32)))*MA2
        if m!='M': f3=f3*(1-MB2)+MOU2[m]*MB2
        f[...,:3]=f3.clip(0,255).astype(np.uint8); T=lambda L:warp(L,.5415,858,YY(1172)-549,ax=862/1449,ay=900/2576)[0]; _st[k]=(T(f),T(r))
    return _st[k]
_fl3=fl3; AKYS_=[None]
def fl3(uz,m='M'): return _fl3(uz,m) if AKYS_[0] is None else fl5(uz,AKYS_[0],m)
EYE['skard']=akys(-14,-26); EYE['jay']=akys(-24,6)               # (apvertus) į laistytuvus viršuje kairėje; į Jay
