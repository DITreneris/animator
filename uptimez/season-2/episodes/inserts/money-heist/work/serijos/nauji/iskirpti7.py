"""Gemini, sausio 2, 11:11: kabo ant virvės, 8 pozos. Nuimta visa virvė virš kumščio ir laisvas galas po kojomis (juos piešia kodas), 6 ir 7 – dar ir antra virvė.
-> virve8_1..8.png (be 4: ten galas guli ant veido) ir virve8.json: kumštis, virvės ašis, kur prasideda kodo uodega (langelio taškais)."""
import cv2,numpy as np,json,sys
D="/home/claude/ag/heist/serijos/nauji/"; i=cv2.imread(D+"src/filipe_virve_nukirpta_8.jpg").astype(np.float32); W,H=644,724
VIRS={1:[[(300,0),(420,0),(420,127),(300,127)]],2:[[(290,0),(420,0),(420,128),(290,128)]],3:[[(300,0),(643,0),(643,392),(486,392),(440,362),(404,300),(400,125),(300,125)]],5:[[(300,0),(420,0),(420,126),(300,126)]],
 6:[[(200,0),(643,0),(643,240),(400,240),(395,176),(364,164),(358,147),(200,145)]],7:[[(280,0),(420,0),(420,166),(280,166)],[(372,120),(560,120),(560,300),(440,372),(366,386),(352,384),(352,366),(374,352),(392,300),(392,250)]],8:[[(200,0),(360,0),(360,196),(290,202),(200,150)]]}
J={}
for n in (1,2,3,5,6,7,8):
    x0,y0=(n-1)%4*W,(n-1)//4*725; c=i[y0+1:y0+H-1,x0:x0+W]; bg=np.median(c[200:500,:60].reshape(-1,3),0); B,G,R=c[...,0],c[...,1],c[...,2]; e=G-np.maximum(B,R); E=bg[1]-max(bg[0],bg[2]); al=1-np.clip((e-E*.10)/(E*.80),0,1); al[al<.06]=0
    F=(c-(1-al[...,None])*bg).clip(0,255); F[...,1]=np.minimum(F[...,1],np.maximum(F[...,0],F[...,2])+4*al)
    m=np.zeros(al.shape,np.float32); [cv2.fillPoly(m,[np.int32(P)],1.) for P in VIRS[n]]; al2=al*(1-m)
    tan=(F[...,2]>150)&(F[...,2]-F[...,0]>70)&(F[...,1]>95)&(al>.9); q=dict()
    if n==7: q=dict(uodega=[318,560,322])      # jo uodegos lape nėra: kodo virvė išlenda iš po kūno
    elif n!=8:
        d={}; v=None
        for y in range(700,545,-1):
            r=np.where((al2[y]>.5)&(np.arange(W)<(400 if v is None else v+16))&(np.arange(W)>(230 if v is None else v-16)))[0]
            if len(r)>6 and len(r)<32: v=(r.min()+r.max())/2; d[y]=float(v)
        t=next(y for y in (600,590,580,610,620,630,640) if y in d and y-20 in d); [al2.__setitem__((slice(t,None),slice(int(min(d.values()))-16,int(d[t])+14)),0.)]; q=dict(uodega=[d[t],t,d[t-20]])
    k,l,s,_=cv2.connectedComponentsWithStats((al2>.4).astype(np.uint8)); big=1+s[1:,4].argmax(); keep=cv2.dilate((l==big).astype(np.uint8),np.ones((3,3),np.uint8)); al2*=keep
    cv2.imwrite(D+"virve8_%d.png"%n,np.dstack([np.where(al[...,None]>0,F/np.maximum(al[...,None],.02),0).clip(0,255),al2*255]).astype(np.uint8)); J[n]=q
json.dump(J,open(D+"virve8.json","w")); print(J)
