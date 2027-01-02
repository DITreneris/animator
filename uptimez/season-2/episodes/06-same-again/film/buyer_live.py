import cv2,numpy as np
D="/home/claude/e06g/"
p=cv2.imread(D+'e06_shop_empty_v1.png')
def prep(src):
    F=cv2.imread(D+src+'.png')
    d=np.abs(cv2.GaussianBlur(F,(5,5),0).astype(int)-cv2.GaussianBlur(p,(5,5),0).astype(int)).max(2)
    m=(d>35).astype(np.uint8)*255; m[:900]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>3000: k[l==i]=255
    inv=255-k; n2,l2,st2,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n2):
        if st2[i,4]<20000: k[l2==i]=255
    fm=cv2.dilate(k,np.ones((3,3),np.uint8))>0
    hsv=cv2.cvtColor(F,cv2.COLOR_BGR2HSV); sk=cv2.inRange(hsv,(5,30,150),(25,170,255)); sk[:900]=0; sk[1400:]=0; sk[:,600:]=0
    n,l,st,_=cv2.connectedComponentsWithStats(sk)
    kk=[i for i in range(1,n) if st[i,1]<1010 and st[i,4]>15000 and abs(st[i,2]-st[i,3])<60][0]
    head=(l==kk).astype(np.uint8)*255
    cn,_=cv2.findContours(head,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); hf=np.zeros_like(head); cv2.drawContours(hf,cn,-1,255,-1)
    head=cv2.dilate(hf,np.ones((25,25),np.uint8))>0
    head_core=cv2.dilate(hf,np.ones((9,9),np.uint8))>0               # the head and its outline only: the light halo around it lets the buyer through
    ys,xs=np.where(head); cx=(xs.min()+xs.max())//2
    ant=np.zeros_like(fm); ant[900:1012,cx-35:cx+45]=True; ant&=(F.max(2)<110)&fm
    bgl=np.abs(cv2.GaussianBlur(F,(9,9),0).astype(int)-cv2.GaussianBlur(p,(9,9),0).astype(int)).max(2)<28
    door=np.zeros_like(fm)
    if 'k13' in src:
        door=np.abs(F.astype(int)-p.astype(int)).max(2)>40; door[:370]=False; door[920:]=False; door[:,:340]=False
    win=F.copy(); win[425:886,0:340]=p[425:886,0:340]
    return dict(F=F,win=win,fm=fm,head=head,head_core=head_core,ant=ant,bgl=bgl,door=door)
def buyer_mask(B):
    d=np.abs(B.astype(int)-p.astype(int)).max(2)>40; d[:,620:]=False; d[1350:]=False; d[:400]=False
    bm=cv2.morphologyEx(d.astype(np.uint8)*255,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    bm=cv2.morphologyEx(bm,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(bm)
    if n<2: return np.zeros(bm.shape,bool)
    k=1+np.argmax(st[1:,4]); bm=(l==k).astype(np.uint8)*255
    inv=255-bm; n2,l2,st2,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n2):
        if st2[i,4]<5000: bm[l2==i]=255
    return bm>0
def comp(P,B,exclude=None):
    bm=buyer_mask(B); out=P['win'].copy(); out[bm]=B[bm]
    top=np.zeros_like(bm); top[:1070]=True                        # above the shoulders the buyer passes behind the head only
    fm=P['fm'] & ~(bm & ~P['head_core'] & (P['bgl']|top)); fm|=P['ant']
    if exclude is not None:
        fm=fm & ~exclude
        if 'clean' not in P:                                            # where the drawn Don stood: the frame's own wall and floor, row by row (no ghost)
            import pam as _PM
            P['clean'] = _PM.row_fill(P['win'], exclude)
        out[exclude & ~bm]=P['clean'][exclude & ~bm]
    out[fm]=P['F'][fm]; out[P['door']]=P['F'][P['door']]
    return out
