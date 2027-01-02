"""Gemini, sausio 2, 11:21: šuolis ant virvės, 8 pozos. Nuimta virvė virš kumščio ir laisvas galas (juos piešia kodas). -> suolis8_1..8.png, suolis8.json: uodega = [x,y pradžia, x,y truputį anksčiau]"""
import cv2,numpy as np,json
D="/home/claude/ag/heist/serijos/nauji/"; i=cv2.imread(D+"src/filipe_virve_suolis_8.jpg").astype(np.float32); W,H=644,724
def dez(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
L5=[(200,0),(643,0),(643,295),(480,295),(425,250),(398,235),(392,175),(372,132),(343,118),(285,115),(200,115)]
NU={1:[dez(400,0,500,207),dez(405,350,500,600)],2:[dez(390,0,480,111),dez(405,350,480,620)],3:[dez(350,0,430,84),[(412,300),(500,280),(500,560),(415,560),(415,450)]],4:[dez(290,0,370,130)],5:[L5],6:[[(x-9,y) for x,y in L5]],7:[dez(230,0,400,160)],8:[[(120,0),(300,0),(300,159),(232,163),(215,170),(120,175)],dez(323,160,470,262)]}
TY={4:600,5:600,6:600,7:590}; FX={1:(433,350,432,330),2:(430,350,427,325),3:(421,300,410,268),8:(321,240,300,232)}; J={}
for n in range(1,9):
    x0,y0=(n-1)%4*W,(n-1)//4*725; c=i[y0+1:y0+H-1,x0:x0+W]; bg=np.median(c[200:500,:60].reshape(-1,3),0); B,G,R=c[...,0],c[...,1],c[...,2]; e=G-np.maximum(B,R); E=bg[1]-max(bg[0],bg[2]); al=1-np.clip((e-E*.10)/(E*.80),0,1); al[al<.06]=0
    F=(c-(1-al[...,None])*bg).clip(0,255); F[...,1]=np.minimum(F[...,1],np.maximum(F[...,0],F[...,2])+4*al); m=np.zeros(al.shape,np.float32); [cv2.fillPoly(m,[np.int32(P)],1.) for P in NU[n]]; a2=al*(1-m)
    if n in FX: q=FX[n]
    else:
        t=TY[n]; d={}; v=None
        for y in (t,t-20):
            e_=np.diff(np.r_[0,(a2[y,200:400]>.5).astype(int),0]); S=[(a+b)/2+200 for a,b in zip(np.where(e_==1)[0],np.where(e_==-1)[0]) if 8<b-a<34]; print(n,y,S); d[y]=min(S,key=lambda q:abs(q-303))
        a2[t:,int(d[t])-90:int(d[t])+15]=0; q=(d[t],t,d[t-20],t-20)
    k,l,s,_=cv2.connectedComponentsWithStats((a2>.4).astype(np.uint8)); a2*=cv2.dilate((l==1+s[1:,4].argmax()).astype(np.uint8),np.ones((3,3),np.uint8)); cv2.imwrite(D+"suolis8_%d.png"%n,np.dstack([np.where(al[...,None]>0,F/np.maximum(al[...,None],.02),0).clip(0,255),a2*255]).astype(np.uint8)); J[n]=[float(z) for z in q]
json.dump(J,open(D+"suolis8.json","w")); print(J)
