"""Gemini, 2 Jan 2027, 10:29: the landing, 16 poses (01 falls ... 06-09 hit ... 16 breathes out, eyes closed) and one large hit drawing. All 16 keep one canvas: same scale, same place in the cell. nusileidzia.json: feet (lowest shoe) per pose in canvas pixels."""
import cv2,numpy as np,json,iskirpti as I0
i=cv2.imread("src/filipe_nusileidzia_16.jpg").astype(np.float32); H,W=i.shape[:2]; print(W,H)
mg=(np.minimum(i[...,0],i[...,2])-i[...,1]>120); gx=mg.mean(0)>.15; gy=mg.mean(1)>.45
def runs(g): e=np.flatnonzero(np.diff(np.r_[0,g.astype(int),0])); return [(a,b) for a,b in zip(e[::2],e[1::2]) if b-a>200]
X,Y=runs(gx),runs(gy); print(X,Y); assert len(X)==4 and len(Y)==4; w=min(b-a for a,b in X)-12; h=min(b-a for a,b in Y)-12; J={}
U=3
for n in range(16):
    x0,y0=X[n%4][0]+6,Y[n//4][0]+6; c=cv2.resize(i[y0:y0+h,x0:x0+w],None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC); bg=np.median(c[:30].reshape(-1,3),0); d=np.linalg.norm(cv2.GaussianBlur(c,(0,0),1.2)-bg,axis=2)
    b=(d<115).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(b); ok=s[:,4]>60; ok[0]=False; f=(~ok[l]).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+s[1:,4].argmax()).astype(np.uint8); f=cv2.erode(f,np.ones((3,3)))
    a=cv2.GaussianBlur(f.astype(np.float32),(0,0),1.); core=cv2.erode(f,np.ones((3,3)),iterations=2); _,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(core); m=np.zeros(lab.max()+1,int); m[lab[ys,xs]]=np.arange(len(ys)); r=core==0; c2=c.copy(); c2[r]=c[ys[m[lab[r]]],xs[m[lab[r]]]]
    q=(np.minimum(c2[...,0],c2[...,2])-c2[...,1]>70)&(np.abs(c2[...,0]-c2[...,2])<80)&(c2[...,2]>130); a*=1-cv2.GaussianBlur(cv2.dilate(q.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)
    cv2.imwrite("nusileidzia_%02d.png"%(n+1),np.dstack([c2.clip(0,255),a*255]).astype(np.uint8)); ys,xs=np.where(a>.5); J["%02d"%(n+1)]=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]
json.dump(J,open("nusileidzia.json","w")); print(J); I0.key("filipe_nusileido",110,False)
if __name__=="__main__":
    def on(p,hh,bg): o=cv2.imread(p,-1); a=o[...,3:]/255.; x=(o[...,:3]*a+np.array(bg)*(1-a)).astype(np.uint8); return cv2.resize(x,(int(x.shape[1]*hh/x.shape[0]),hh),interpolation=3)
    cv2.imwrite("/tmp/k6.png",np.vstack([np.hstack([on("nusileidzia_%02d.png"%(r*4+k+1),420,(95,60,35)) for k in range(4)]) for r in range(4)]))
