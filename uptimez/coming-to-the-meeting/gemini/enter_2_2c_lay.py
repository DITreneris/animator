import cv2,numpy as np,glob
w=cv2.imread("enter_2_2c_work.png").astype(np.float32)
cm=cv2.dilate(cv2.imread("/tmp/gk/client_mask_22c.png",0),np.ones((9,9),np.uint8))
def nblur(img,wt,s=31):
    k=(0,0)
    a=cv2.GaussianBlur(img*wt[...,None],k,s); b=cv2.GaussianBlur(wt,k,s)
    return a/np.maximum(b,1e-3)[...,None]
order='a2fe3b6c b5c0e118 560e09b0 6cf96c0a 3194da90 63885a3d d2289d48 60998d9a'.split()
for i,n in enumerate(order):
    p=cv2.imread("enter_2_2c_g_%s.png"%n).astype(np.float32)
    d=np.abs(p-w).sum(2)
    rough=cv2.dilate(((d>110)&(cm==0)).astype(np.uint8),np.ones((31,31),np.uint8))
    wt=(1-rough).astype(np.float32)*(cm==0)
    R=nblur(w,wt)/np.maximum(nblur(p,wt),1)
    pm=np.clip(p*R,0,255)
    d2=np.abs(pm-w).sum(2)
    m=((d2>60)&(cm==0)).astype(np.uint8); m[:180]=0; m[:, :250]=0
    hsv=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_BGR2HSV)
    hair=((hsv[...,0]>15)&(hsv[...,0]<38)&(hsv[...,1]>112)&(hsv[...,2]>228)).astype(np.uint8)
    hz=np.zeros_like(hair); hz[250:720,420:760]=1
    m|=hair*hz*(cm==0)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8))
    k,lab,st,_=cv2.connectedComponentsWithStats(m)
    j=1+np.argmax(st[1:,4]); m=(lab==j).astype(np.uint8)
    ff=m.copy(); h,wd=m.shape; mm=np.zeros((h+2,wd+2),np.uint8); cv2.floodFill(ff,mm,(0,0),1); m=m|(1-ff)
    m=m*(cm==0)
    # above the waist: only what is hers (hair, red, gold, dark outline, the grey jacket), holes filled
    H,S,V=hsv[...,0].astype(int),hsv[...,1].astype(int),hsv[...,2].astype(int)
    red=((H<8)|(H>170))&(S>120)
    core=(hair>0)|red|((V<90)&(d2>40))|((S<60)&(d2>60))
    core=(core&(cm==0)&(m>0)).astype(np.uint8)
    core=cv2.morphologyEx(core,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    k2,l2,s2,_=cv2.connectedComponentsWithStats(core); jj=1+np.argmax(s2[1:,4]); core=(l2==jj).astype(np.uint8)
    ff=core.copy(); mm=np.zeros((h+2,wd+2),np.uint8); cv2.floodFill(ff,mm,(0,0),1); core=core|(1-ff)
    m[:760]=core[:760]
    fine=((d2>45).astype(np.uint8))
    fine=cv2.morphologyEx(fine,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    fd=cv2.dilate(fine,np.ones((5,5),np.uint8)); fd[:760]=1
    m=m*fd
    a=cv2.GaussianBlur(m.astype(np.float32)*255,(5,5),0)/255.
    out=(p*a[...,None]+w*(1-a[...,None])).astype(np.uint8)
    cv2.imwrite("enter_2_2c_k%d.png"%(i+1),out)
    ys,xs=np.nonzero(m); print(i+1,n,"bottom",ys.max(),"x",xs.min(),xs.max(),"area",m.sum())
