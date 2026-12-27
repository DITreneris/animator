from bib import *
R0=REF[1].astype(np.float32); hh,ww=R0.shape[:2]
S=dict(M=('REF',0),mazas=('v2',8),E=('REF',7),A=('REF',1),AA=('REF',2),O=('v5',12),EE=('v2',4),F=('v5',16))
def src(k): s,i=S[k]; return (REF[i] if s=='REF' else cv2.imread(f'bib/{s}_{i:02d}.png')).astype(np.float32)
m=np.zeros((hh,ww),np.float32); cv2.fillPoly(m,[np.int32([(172,468),(372,468),(350,553),(194,553)])],1); m=cv2.GaussianBlur(m,(0,0),2)[...,None]
def mouth(k):
    x=src(k); r=(slice(455,464),slice(185,205)); off=np.median((R0-x)[500:545,190:205].reshape(-1,3),axis=0); return np.clip(R0*(1-m)+(x+off)*m,0,255).astype(np.uint8)
if __name__=='__main__':
    o=np.hstack([mouth(k) for k in S]); cv2.imwrite('t.png',cv2.resize(o,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))
    c=np.vstack([np.hstack([cv2.resize(cv2.imread(f'bib/v2_{i:02d}.png'),(300,360)) for i in (1,2,3,4,5,6,7,8)])]); cv2.imwrite('t3.png',c)
    import light,gscene; 
    r=gscene.G('can'); b=np.full(r.shape[:2]+(3,),200,np.uint8); a=r[...,3:]/255.; cv2.imwrite('t2.png',np.hstack([cv2.resize((b*(1-a)+r[...,:3]*a).astype(np.uint8),(900,int(900*r.shape[0]/r.shape[1])))]))
    cv2.imwrite('t4.png',gscene.macro())
