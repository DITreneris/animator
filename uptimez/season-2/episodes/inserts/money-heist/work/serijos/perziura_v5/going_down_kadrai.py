"""Going Down, peržiūra: tik pakeistos scenos, tik kadrai.   . /tmp/cv/env.sh; python3 going_down_kadrai.py [vardas ...]   -> down/*.png"""
import sys; AR=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/perziura_v5","/home/claude/ag/heist/serijos/patikra_4/v7"]
import gd7_film as G7; from gd7_film import *; import sedi as S
OUT="/home/claude/ag/heist/serijos/perziura_v5/down/"; CX0=285.; KH=.56; K2.X0=CX0
# ---------- mašina 45 kairiau, vagis ant sparno
def masina5(im,a=0.,dy=0.):
    im=im.copy(); R=(slice(int(1268*Z),int(1560*Z)),slice(0,int(770*Z))); im[R]=G.BG("street5",lambda:pt(b.PL.copy(),lambda c:(c.save(),c.translate(CX0,G.Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill())))[R]
    hx,hy=P4b.WH[1]; X,Y=CX0+(hx-958)*.40,G.Y0+(hy-1010)*.40; p=P4b.parts()
    for q,a_,d_ in ((b.don_car("back"),a,dy),(p["body"],a,dy),(p["wheels"],0,0),(p["over"],a,dy)): im=st(im,q,.40,hx,hy,X,Y+d_,a_)
    return im
for f_ in ("full_shut","hitbase"): o_=getattr(G,f_); setattr(G,f_,(lambda o_:lambda *a,**k:masina5(o_(*a,**k)))(o_))
NV={"kelia":"filipe_kelia_1_sausas","veido":"filipe_prie_veido","krutines":"filipe_prie_krutines"}
def sp(n): return K2.hug() if n==118 else K2.g(n) if isinstance(n,int) else nau(NV[n],None if n=="kelia" else GAIN)
def sedi5(im,n,dy=0.): return S.sedi(st,im,sp(n),n,dy,CX0)
G.seat_=lambda im,n,dy=0:sedi5(im,n,dy)
def dang(v): return G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True))
def zenk(im,L,w=4.5): return pt(im,lambda c:([(c.move_to(x,y),c.line_to(x+dx,y+dy)) for x,y,dx,dy in L],c.set_source_rgb(1,1,1),c.set_line_width(w),c.stroke()))
def h1(): im=masina5(G.BG("G0",lambda:G.hitbase()),1.8,4.); d=4+1.8*DY*.8; im=st(im,K2.g(508),.52,200,214,S.SX+CX0-330,S.SY+d,0); im=P4b.puffs(im,.03); return vaizdas(b.burst(im,G.HX-6,1376,120,185,11),*KAM_O)[0]
def h2(): im=G.BG("G0",lambda:G.hitbase()); return vaizdas(sedi5(im.copy(),505),*KAM_O)[0]
def gaudo(n,a,d,w=()): return vaizdas(zenk(sedi5(masina5(dang(0),a,d),n,DY*a*.8+d),w),*KAM_F)[0]
def h3(): X,Y=122,1262; return gaudo("kelia",.8,1.5,[(X+s*q,Y+e,s*14,f) for s,q,e,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))])
def h4(): return gaudo("veido",1.2,2.2)
def h5(): return gaudo("krutines",1.6,3.)
def h6(): q,x0,y0,k=vaizdas(sedi5(dang(0).copy(),118),*KAM_F); return zodis(q,x0,y0,k,"Perfetto.",470,560,450,178,96,(133,1311))
# ---------- televizorius: pultelis išjungia ir jį
@G.b.once
def moja():
    p,f=S3.fkp(S3.S2+"fk_2.png"); p=p.copy(); q=p[...,:3]; a=p[...,3]; m=np.minimum(q[...,0],q[...,2])-q[...,1]; near=cv2.dilate((a<.1).astype(np.uint8),np.ones((11,11),np.uint8))>0; ex=np.where(near&(m>3*a),m-3*a,0); q[...,0]-=ex; q[...,2]-=ex; return p,f
def tvm(): p,f=moja(); return b.tv_pic(cv2.resize(p,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA))
def tv0():
    q=b.tv_pic(None).copy(); q[...]=(26,18,16); h,w=q.shape[:2]; return pt(q.astype(np.float32),lambda c:(c.rectangle(w*.14,h/2-5,w*.72,10),c.set_source_rgb(.72,.86,1),c.fill(),c.save(),c.translate(w/2,h/2),c.scale(44,20),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,1,1),c.fill()),1)
DU=(350,985,482); TV_=(577,1087.5,330)
def dvi(n,man,tv=tvm):
    im=K4.det(n,tv(),k=.345); return vaizdas(man(im),*DU)[0]
def stovi(im): p,f=moja(); h,w=p.shape[:2]; return st(im,p,.45/f,w*.52,h*.985,164,SL(3)+4)
def t1(): return dvi(214,stovi)
def t2(): return vaizdas(K4.det(214,tvm(),k=.345),*TV_)[0]
def t3(): return dvi(216,stovi)
def t4(): return vaizdas(K4.det(213,tvm(),k=.345),*TV_)[0]
def t5(): return vaizdas(K4.det(213,tv0(),k=.345),*TV_)[0]
def t6(): return dvi(213,lambda im:G.fall_lines(body(im,503,150,1016,.45,8),146,944,60),tv0)
def t7(): return dvi(218,lambda im:G.fall_lines(body(im,115,138,1236,.44,-12),134,1162,90),tv0)
# ---------- Cainas: pro šoninį langą tik galva, ranka ir krūtinė
CN={"A":("cain_siekia_A",KA,(680,432),(432,560)),15:("cain_s15",KS,(290,154),(160,240)),16:("cain_s16",KS,(292,174),(180,240))}
def batas(p):
    """už nugaros kyšantis batas (mėlyna klešnė) nuimtas, švarkas lieka"""
    q=p[:75,292:]; m=((q[...,0]>q[...,2]+15)&(q[...,3]>.3)).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7),np.uint8)); red=(q[...,2]>q[...,0]+60)&(q[...,2]>110); m[red]=0; m[:38]=1; q*=(1-m)[...,None]
def cainas5(im,v,x,y,rot=0):
    n,k,(px,py),(r,c0)=CN[v]; p=nau(n).copy(); p[r:,c0:]=0; (v==16 and batas(p)); o=im.copy(); im=st(im,p,k,px,py,x,y,rot); s=slice(int(207.5*Z),None); im[:,s]=o[:,s]; return im
def cain(t,v,x,y,rot=0):
    u=t-N["bag"]; c=kam_b(t); im=G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(); im=G.leaf(im,148); x1,y1,r,k=krepsio_kelias(max(u,0))
    if u>.16: im=lines(im,[(x1-28,y1-44,min(170,190*u)),(x1,y1-54,min(200,230*u)),(x1+28,y1-44,min(150,170*u))])
    im=st(im,b.bagl(),k,630,600,x1,y1,r); im=cainas5(im,v,x,y,rot); return vaizdas(G.seat_(im,506),*c)[0]
def k1_(): return F.s10(15.96)
def k2_(): return cain(16.30,"A",199,SL(1)+2)
def k3_(): return cain(16.43,15,192,SL(1)+3,3)
def k4_(): return cain(16.56,16,190,SL(1)+4,0)
# ---------- pagauna: vienodos galvos (46-47 vienetai) prieš ir po
def grip5(im,n,x0,dy=0,rot=0):
    o=im.copy(); p=K2.g(n); h,w=p.shape[:2]; foot={401:357,402:357,403:369}.get(n,h); im=st(im.copy(),p,KH,300,foot,x0+150,b_(1)+17+dy,rot); s=(slice((b_(1)-1)*Z,(b_(1)+120)*Z),slice(174*Z,420*Z)); im[s]=o[s]; s=(slice((SL(1)+1)*Z,(b_(1)+60)*Z),slice(174*Z,228*Z)); im[s]=o[s]; return K4.bagon(im)
bg1=lambda:G.BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"])).copy()
def r1():
    K=kadro(grip5(bg1(),405,150),KAM_A); f=1.90-N["krinta"]; F.virve_viena(K,f); siekia(K,118,494); y=F.kritimas(f); S3.bruksniai(K,[(x,y-46-q,x,y-46-q-l) for x,q,l in ((60,0,70),(80,26,100),(112,8,80))],2.4); return K.out()
def r2(): im=grip5(bg1(),401,90,0,4); return vaizdas(zenk(im,[(118,494,-9,-11),(131,490,1,-14),(145,495,10,-10)],4),*KAM_A)[0]
def r3(): im=grip5(bg1(),403,78,0,10); q,x0,y0,k=vaizdas(im,*KAM_A); return zodis(q,x0,y0,k,"Vote Cain!",588,300,452,165,88,(206,478))
VISI=dict(h1=h1,h2=h2,h3=h3,h4=h4,h5=h5,h6=h6,k1=k1_,k2=k2_,k3=k3_,k4=k4_,r1=r1,r2=r2,r3=r3,t1=t1,t2=t2,t3=t3,t4=t4,t5=t5,t6=t6,t7=t7)
if __name__=="__main__":
    for k,f in VISI.items():
        if not AR or k in AR: cv2.imwrite(OUT+k+".png",np.asarray(f()).clip(0,255).astype(np.uint8))
