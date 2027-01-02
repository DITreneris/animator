"""Gemini, sausio 2, 11:32: Pam paima virvę, pozos 2–5 (rausvas fonas) -> pamv_2..5.png, 2 kartus padidinta. Nuimta virvė kairiau kumščio; laisvas galas po kumščiu lieka piešinyje – jį uždengia stalas."""
import cv2,numpy as np
D="/home/claude/ag/heist/serijos/nauji/"; i=cv2.imread(D+"src/pam_virve_8.jpg").astype(np.float32); W,H=644,724
NU={2:(0,152),3:(0,119),4:(0,120),5:(0,121)}
for n in (2,3,4,5):
    x0,y0=(n-1)%4*W,(n-1)//4*725; c=cv2.resize(i[y0+1:y0+H-1,x0:x0+W],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); bg=np.median(c[:60].reshape(-1,3),0); d=np.linalg.norm(cv2.GaussianBlur(c,(0,0),.8)-bg,axis=2)
    f=(d>120).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(1-f); f[np.isin(l,[j for j in range(1,k) if s[j,4]<80])]=1; k,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+s[1:,4].argmax()).astype(np.uint8); f=cv2.erode(f,np.ones((3,3),np.uint8))
    core=cv2.erode(f,np.ones((3,3),np.uint8),iterations=2); _,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(core); m=np.zeros(lab.max()+1,int); m[lab[ys,xs]]=np.arange(len(ys)); r=core==0; c2=c.copy(); c2[r]=c[ys[m[lab[r]]],xs[m[lab[r]]]]
    a=cv2.GaussianBlur(f.astype(np.float32),(0,0),.9); a[:,:NU[n][1]*2]=0; cv2.imwrite(D+"pamv_%d.png"%n,np.dstack([c2.clip(0,255),a*255]).astype(np.uint8))
