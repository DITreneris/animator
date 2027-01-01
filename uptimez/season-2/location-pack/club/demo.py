import glob,cv2,numpy as np,club_kit as C
S=[]
im=C.people(C.room("front",.45),[(200,1420,1.1,"hat"),(860,1420,1.1,"lady",True)]); S.append(("front",C.table(im,"front",.45)))
S.append(("window + neon",C.neon("all",.6))); S.append(("above, seated",C.seated(C.room("above",.7))))
im=C.people(C.room("side",.5),[(395,1390,.6,"lady",True),(600,1390,.6,"hat")],up=True); S.append(("side, hands up",C.table(C.sign(im,898,1094,.66,60),"side",.5)))
im=C.sign(C.room("sign_wall",.5),540,880,2.05,180,True); S.append(("sign_wall",C.people(im,[(110,2010,1.25,"hat"),(400,2010,1.3,"lady"),(690,2010,1.25,"bald"),(985,2010,1.25,"hat")],up=True)))
T=[]
for n,v in S:
    g=np.full((756,408,3),245,np.uint8); g[40:751,4:404]=cv2.resize(v.clip(0,255).astype(np.uint8),(400,711),interpolation=cv2.INTER_AREA); cv2.putText(g,n,(8,28),0,.75,(30,30,30),2,cv2.LINE_AA); T.append(g)
top=np.hstack(T); w=top.shape[1]; N=17; q=w//N; P=[]
for f in sorted(glob.glob(C.HERE+"sign/*.png"))+sorted(glob.glob(C.HERE+"props/*.png")):
    a=cv2.imread(f,-1).astype(np.float32); x,y,bw,bh=cv2.boundingRect((a[...,3]>20).astype(np.uint8)); a=a[y:y+bh,x:x+bw]; k=min((q-14)/bw,(q-14)/bh); a=cv2.resize(a,(max(1,int(bw*k)),max(1,int(bh*k))),interpolation=cv2.INTER_AREA); c=np.full((q,q,3),(196,178,170),np.float32); yy,xx=(q-a.shape[0])//2,(q-a.shape[1])//2; al=a[...,3:]/255; c[yy:yy+a.shape[0],xx:xx+a.shape[1]]=c[yy:yy+a.shape[0],xx:xx+a.shape[1]]*(1-al)+a[...,:3]*al; P.append(c.astype(np.uint8))
while len(P)%N: P.append(np.full((q,q,3),(196,178,170),np.uint8))
g=np.vstack([np.hstack(P[i:i+N]) for i in range(0,len(P),N)]); g=np.hstack([g,np.full((g.shape[0],w-g.shape[1],3),(196,178,170),np.uint8)]); cv2.imwrite(C.HERE+"club_kit_sheet.png",np.vstack([top,g]))
