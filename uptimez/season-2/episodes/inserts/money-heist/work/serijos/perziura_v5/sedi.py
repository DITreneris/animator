"""Kaip Filipe sėdi ant įlenkto kapoto. Viena vieta 4 ir 5 serijai (namo vienetai, 1080x1920; mašina X0=330, Y0=1500, mastelis .40, kaip abiejuose filmuose).
Sėdynė – sparno viršutinis kraštas dešinėje įlenkimo pusėje. Blauzdos kabo virš sparno už rato, todėl ratlankis lieka atviras.

  vieta(n,dy=0)        -> (k,px,py,x,y,rot): piešinio taškas px,py atsistoja ant x,y masteliu k. Tinka abiem varikliams:
                          4 serija  K4._st(im,p,k,px,py,x,y,rot)          5 serija  cellz(s,n,*vieta(n))   arba  s.st(p,k,px,py,x,y,rot)
  seselis(p,n,z=1)     -> kontaktinis šešėlis ant sparno, tokio pat dydžio drobė kaip p: piešti PRIEŠ figūrą tuo pačiu tašku ir masteliu; z – kiek kartų p padidintas
  sedi(st,im,p,n,dy=0) -> šešėlis ir figūra vienu kvietimu; st – funkcija st(im,p,k,px,py,x,y,rot)
n: fk numeris (113, 118, 502, 504-507) arba nauji piešiniai "k1".."k8", "kelia", "veido", "krutines".
X0 – mašinos vieta (330 iki šiol; 4 serijai siūloma 285: mašina 45 kairiau, tada vagis lieka ten, kur buvo, ir krepšys krinta pro palanges kaip iki šiol).
dy – kiek nusėdo mašina (kartu su kėbulu). Reikia tik cv2 ir numpy."""
import cv2,numpy as np
SX,SY=155.,1389.                                             # sėdynė; sena vieta buvo 118, prieš pat ratą
RATAS=(135.5,1449.,54.5)                                     # priekinio rato centras ir spindulys
KL=.11125; _r=lambda r,tx,ty:(KL*r,(311-tx)/r,(1600-ty)/r)
POZOS={113:(.50,45,246),118:(.50,45,236),502:(.52,70,187),504:(.50,62,238),505:(.50,55,249),506:(.50,78,272),507:(.50,45,236),
 "k1":(.262,105,431),"k2":(.262,70,430),"k3":(.262,100,431),"k4":(.262,100,431),"k5":(.262,80,444),"k6":(.262,75,441),"k7":(.262,100,435),"k8":(.262,75,441),
 "kelia":(KL,311,1600),"veido":_r(1.2198,114.5,550.6),"krutines":_r(1.2164,59.0,614.0)}          # k ir šlaunų apačios vidurys piešinyje
KRASTAS=[(73,1378),(82,1380),(92,1386),(101,1393),(110,1397),(118,1398),(127,1396.5),(136,1392),(145,1385.5),(154,1377.5),(163,1370.5),(172,1366),(190,1363),(230,1361)]     # sparno viršus
def vieta(n,dy=0.,X0=330.): k,px,py=POZOS[n]; return k,px,py,SX+X0-330.,SY+dy,0
def seselis(p,n,z=1):
    k,px,py=POZOS[n]; h,w=p.shape[:2]; a=p[...,3].astype(np.float32); a=a/255 if a.max()>1.5 else a; X=lambda u:SX+(u/z-px)*k; Y=lambda v:SY+(v/z-py)*k
    d=max(1,int(round(4.6*z/k))); b=np.zeros_like(a); b[int(d*.75):,d:]=a[:h-int(d*.75),:w-d]; f=max(3,int(5*z/k)); b=np.maximum(b,cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),.6)*0)
    U,V=np.meshgrid(X(np.arange(w)),Y(np.arange(h))); e=np.interp(U,[q[0] for q in KRASTAS],[q[1] for q in KRASTAS]); m=b*(V>e+1.5)*(V<1457)*(U<229)*(np.hypot(U-RATAS[0],V-RATAS[1])>RATAS[2]-0)
    s=cv2.GaussianBlur(m.astype(np.float32),(0,0),max(.6,.5*z/k))*.50; t=b*(np.hypot(U-RATAS[0],V-RATAS[1])<=RATAS[2])*(V>e+1.5)*.35; s=np.maximum(s,t.astype(np.float32)); c=np.float32((26,6,58) if p[...,:3].max()>1.5 else (.10,.02,.23))
    return np.dstack([s[...,None]*c,s]).astype(np.float32)
def sedi(st,im,p,n,dy=0.,X0=330.):
    k,px,py,x,y,r=vieta(n,dy,X0); z=1.
    if k<.2: z=k*2; p=cv2.resize(p,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)        # didelis piešinys pirma sumažinamas: kitaip siūlės virsta brūkšneliais
    v=(k/z,px*z,py*z,x,y,r); return st(st(im,seselis(p,n,z),*v),p,*v)
