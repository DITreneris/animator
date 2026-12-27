import gscene
s=open('gscene.py').read(); a="put(img,layer(dreba if start else fx),sh=None,rim=False)"; w="put(img,layer(stream),sh=None,rim=False)"; c1="put(img,L,sh=(14,16),op=.20,rim=False)"; w2="if not start: put(img,layer(water),sh=None,rim=False)"
for q in (a,w,c1,w2): assert s.count(q)==1,q
exec(s.replace(a,"pass").replace(w,"pass").replace(c1,"pass").replace(w2,"pass"))
Z=np.zeros((1920,1080,4),np.uint8)
CA=macro(hand=Z,on=False,start=True); CB=macro(hand=Z,on=False); CON=macro(hand=Z,on=True,start=True)
F=np.load('rw/F.npy'); A=cv2.imread('Jay_mygtukas_1_pradzia.png'); B=cv2.imread('Jay_mygtukas_2_pabaiga.png'); ON=cv2.imread('g0_ranka_0.png'); FX=cv2.imread('g0_ranka.png')
cf=[np.polyfit(F[0][...,k].ravel()[::97].astype(float),A[...,k].ravel()[::97].astype(float),1) for k in range(3)]
cor=lambda f:np.clip(np.dstack([f[...,k]*cf[k][0]+cf[k][1] for k in range(3)]),0,255).astype(np.uint8)
print('spalva po pataisos',cv2.absdiff(cor(F[0]),A).mean())
def msk(i,big=False,th=26):
    d=(cv2.absdiff(F[i],F[0]).max(2)>th).astype(np.uint8)
    d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); 
    if big:
        d[:,:436]=0; d[:,775:]=0; d[1375:]=0; n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))); d=np.zeros_like(d) if n<2 else (l==1+np.argmax(st[1:,4])).astype(np.uint8)
        cn,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); d[:]=0; cv2.drawContours(d,cn,-1,1,-1)
        h=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV); g=((h[...,0]>38)&(h[...,0]<88)&(h[...,1]>90)).astype(np.uint8); g[1000:]=0; d[cv2.dilate(g,np.ones((7,7),np.uint8))>0]=0; return cv2.GaussianBlur(cv2.erode(cv2.dilate(d,np.ones((5,5),np.uint8)),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.)[...,None]*(1-cv2.dilate(g,np.ones((3,3),np.uint8)))[...,None]
    return cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.2)[...,None]
mix=lambda b,t,m:np.clip(b*(1-m)+t*m,0,255).astype(np.uint8)
dfx=(cv2.absdiff(FX,B).max(2)>10).astype(np.uint8); puf=dfx.copy(); puf[1170:]=0; puf[:,340:]=0; spk=dfx.copy(); spk[:1150]=0
def g1(i,pop):                                              # i – klipo kadras, pop – kadrų nuo iššokimo (<0 dar ne)
    lit=pop<0 or pop in(2,3); o=mix(A,cor(F[i]),msk(i))
    d=(cv2.absdiff(ON,A).max(2)>5)[...,None]; 
    if pop>=0: d=d.copy(); d[680:]=False
    if lit: m=(d*(1-(msk(i)>.3))).astype(np.float32); o=mix(o,ON,m)
    if pop>=1 and (pop//3)%2==0: o=mix(o,FX,cv2.GaussianBlur(spk.astype(np.float32),(0,0),.7)[...,None])
    if pop>=5:
        u=min(1,(pop-5)/5); y=int((1-u)*60)-min(40,(pop-5)*2); M=np.float32([[1,0,0],[0,1,y]]); o=mix(o,cv2.warpAffine(FX,M,(1080,1920)),u*cv2.GaussianBlur(cv2.warpAffine(puf,M,(1080,1920)).astype(np.float32),(0,0),.7)[...,None])
    return o
G1=[g1(round(k*39/13),-1) for k in range(14)]+[g1(40+k,k) for k in range(32)]
# ---- 2 juokas: ta pati kamera, be laistytuvo; mygtukas iš klipo, Jay ranka
from bib import I
r_=I['r1']; kk=r_.shape[1]/2576; import lenta; hc,_=lenta.hand('rodo'); hc=hc[:,::-1].copy()
hole=(cv2.absdiff(CA,CB).max(2)>12); hole[:1165]=False; hole=cv2.GaussianBlur(hole.astype(np.float32),(0,0),1)[...,None]
_b={}
def btn(i):
    if i in _b: return _b[i]
    if i is None: _b[i]=(CA,1163,560); return _b[i]
    m=msk(i,True); o=mix(CA,CB,hole); o=mix(o,cor(F[i]),m); h=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV); rd=(m[...,0]>.5)&((h[...,0]<6)|(h[...,0]>174))&(h[...,1]>170); ys,xs=np.where(rd); top=int(np.percentile(ys,.3)); _b[i]=(o,top,int(np.median(xs[ys<top+25]))); return _b[i]
def finger(im,x,y,rot=-108,sc=1.45):
    f=im.astype(np.float32); L_,M=gscene.warp(hc,sc/kk,x,y,ax=1-(1228-900)/362,ay=(350-315)/390,rot=rot); q=lambda X,Y:M@np.array([(362-(X-900))*kk,(Y-315)*kk,1])
    p1,p2,e=q(921,578),q(1016,690),q(1040,560); v=(p1+p2)/2-e; v/=np.hypot(*v); a_,b_=p1-v*14,p2-v*14
    def arm(c): c.push_group(); poly(c,[tuple(a_),tuple(b_),tuple(b_+v*1500),tuple(a_+v*1500)],'#215c41',7); c.pop_group_to_source(); c.paint()
    put(f,layer(arm),sh=(12,14),op=.2,rim=False); put(f,L_,sh=None,rim=False); return f.clip(0,255).astype(np.uint8)
dl=(cv2.absdiff(CON,CA).max(2)>4)[...,None]; dl[900:]=False
def g2(i,gap,lit,dx=0):
    o,t,x=btn(i); 
    if lit: o=np.where(dl,CON,o)
    return finger(o,x+18+dx,t+22-gap)
seq=[(96,150,0),(96,90,0),(96,35,0),(96,0,0),(96,0,0),(53,0,0),(44,0,0),(45,0,0),(46,0,0)]+[(None,0,1)]*7+[(None,25,1),(None,70,1)]
seq+=[(40,30,0),(41,20,0),(42,20,0),(43,95,0)]
def top(i): return btn(i)[1]
hy=top(42)-20                                              # ranka sustingsta viršuje
G2=[g2(i,g,l) for i,g,l in seq]+[g2(i,top(i)-hy,0) for i in (44,45,46,47,48,49,50,51,52,53,54,56,58,62,66,70)]
G2+=[g2(96,top(96)-hy-30,0),g2(96,0,0),g2(44,0,0),g2(46,0,0)]+[g2(None,0,1,(4,-4,3,-2)[k] if k<4 else 0) for k in range(11)]
half=lambda L:np.array([cv2.resize(x,(1080,1920),interpolation=cv2.INTER_AREA) for x in L])
G1,G2=half(G1),half(G2); np.savez('rw/gagai.npz',G1=G1,G2=G2); print(len(G1),len(G2))
th=lambda L,ii:np.hstack([cv2.putText(cv2.resize(L[i],(216,384),interpolation=cv2.INTER_AREA),str(i),(4,376),0,.7,(0,0,255),2) for i in ii])
cv2.imwrite('an/w.png',np.vstack([th(G1,(0,5,10,13,14,15,17,19,22,27,36,45)),th(G2,(0,3,6,8,10,16,18,19,20,21,22,24)),th(G2,(27,30,33,36,37,38,39,40,41,42,45,len(G2)-1))]))
