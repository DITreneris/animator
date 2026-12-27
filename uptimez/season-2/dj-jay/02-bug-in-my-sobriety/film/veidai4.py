# Floros reakcijos v2 pagal auditą: akys platėja, vokas trūkčioja, šypsena dingsta; poza 2 – „I have an apron.“
W8=_al(P8).astype(np.float32); SK=(105,150,217)
def el(im,c,r,col): p=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(p,((c[0]*16),(c[1]*16)),(r[0]*16,r[1]*16),0,0,360,255,-1,cv2.LINE_AA,4); a=p[...,None]/255.; return im*(1-a)+np.float32(col)*a
def akys(dx,dy,rx=23,ry=29):                                     # apvalios akys, vyzdžiai pasukti
    a=W8.copy()
    for cx in(755,925): a=el(a,(cx,828),(43,50),(252,252,252)); a=el(a,(cx+dx,828+dy),(rx,ry),(38,48,58)); a=el(a,(cx+dx-9,828+dy-11),(7,8),(245,248,250))
    return a
def tiesi(base,w=50):                                            # tiesi burna ant švarios odos (tik pati burna, smakro kontūras lieka)
    x=base.astype(np.uint8).copy(); m=np.zeros(x.shape[:2],np.uint8); cv2.ellipse(m,(841,980),(92,64),0,0,360,255,-1); x=cv2.inpaint(x,m,5,cv2.INPAINT_TELEA); y=cv2.GaussianBlur(x,(0,0),9); k=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.; x=(x*(1-k)+y*k).astype(np.uint8)
    cv2.line(x,(841-w,972),(841+w,972),(28,26,38),10,cv2.LINE_AA); return x
EYE.update(sust=akys(20,-18),wid=akys(12,-8),tus=akys(0,0,11,13),kair=P[...,:3].astype(np.float32)); MOU['T']=tiesi(W8); MOU['A8']=W8
P2=poza_n(2); Q2,DX2,DY2=1.17,-38,-149                      # akys 2 pozoje: (842,820) ir (1047,820)
def flo2(lai=False):
    k=('p2',lai)
    if k not in _ff:
        L=P2.copy()
        if lai: s=lambda q:cv2.warpAffine(q,np.float32([[Q2,0,DX2],[0,Q2,DY2+24]]),(PW,PH)); mm=np.zeros((PH,PW),np.uint8); cv2.fillPoly(mm,[np.int32([(700,672),(1000,672),(1040,760),(1045,850),(1010,880),(660,880),(632,850),(640,760)])],255); m=s(cv2.GaussianBlur(mm,(0,0),4)).astype(np.float32)[...,None]/255; L[...,:3]=(L[...,:3]*(1-m)+s(EYE['lai'])*m).clip(0,255).astype(np.uint8)
        _ff[k]=warp(L,S/Q2,FX+62,FY,ax=(ax*Q2+DX2)/PW,ay=(ay*Q2+DY2)/PH)[0]
    return _ff[k]
def kam(im,z,cx,cy): return cv2.warpAffine(im,np.float32([[z,0,540-cx*z],[0,z,900-cy*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
