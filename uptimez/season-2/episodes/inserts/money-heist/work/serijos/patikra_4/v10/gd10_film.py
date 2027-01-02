"""Going Down v10: rope_3, tv_1, ledge_1 ant v9. Virvė – s3/v10/virve10.py (tas pats dėsnis kaip 3 serijoje).   python3 gd10_juostos.py"""
import sys; AR10=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_4/v9","/home/claude/ag/heist/serijos/s3/v10"]
import virve10 as R; import gd9_film as G9; from gd9_film import *; import inspect
# ---------- Pam langas kaip 3 serijos gale: jos virvės galas guli ant stalo ir eina prie mazgo
_pw={}
def pamwin10(im,act=True):
    if 0 not in _pw: K=S3.Kadras(Z,0,0); K.plate(S3.kambarys(),S3.K5,S3.CX[0]-150*S3.K5,S3.RY[0]-322*S3.K5,(213,202,393,383)); O10.pam_po(K); _pw[0]=K.im.copy()
    s=K4.win(im,0,0); im=im.copy(); q=_pw[0][s]; im[s]=q if act else q*.50+K4.SHADE*.16; return im
import os10_film as O10; K4.pamwin=G.pamwin=pamwin10
# ---------- rope_3: kabo su virve per kumštį (taip baigiasi 3 serija), jau išsigandęs; krinta, paleidžia vieną ranką, Cainas pagauna, visa virvė krinta viena
KAB,PAL,KRI=.62,.08,.23                                      # kabo; kada paleidžia ranką; krinta iki Caino delno
H=R.H0; VL=R.U+R.LT-151.
def kar(w): return 50*w+700*w*w
RT=lambda w:-4*w/.3
def virsus(w,n=17,dx=0.):
    """virvė virš kumščio, kai jis krinta jau w sekundžių"""
    w=max(w,0); h=(H[0]+2*w+dx,H[1]+kar(w)); f=R.FT(n,h); x0_,y0=R.kilpa(R.FT(16,H),(147,999),R.U)[-1]; return h,R.laisva(f,(x0_-14*es(w/.3),y0+20*w+150*w*w),5*cl(w/.15),w) if w>0 else R.kilpa(f,(147,999),R.U)
DX8=-12.
def viena(w):
    """visa paleista virvė nuo nukirpto galo iki laisvo; išsitiesina krisdama"""
    h,P=virsus(KRI,18,DX8); A_=np.float64(P[::-1]+R.uodega(18,h,-2,-10)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(A_,axis=0).T))]; u=np.linspace(0,s[-1],120); A_=np.stack([np.interp(u,s,A_[:,0]),np.interp(u,s,A_[:,1])],1)
    z=w-KRI; q=es(z/.20); v=np.linspace(0,1,120); B_=np.stack([100-12*cl(z/.3)+10*np.sin(v*9+z*7)*(.5+.5*v),A_[0,1]-70+v*VL*.95],1); C=A_*(1-q)+B_*q; L=np.hypot(*np.diff(C,axis=0).T).sum(); m=C[35]; C=m+(C-m)*VL/L; C[:,1]+=(50+1400*KRI)*z+3200*z*z
    return [tuple(c) for c in C]
def rope3(u):
    im=pam_toliau() if u<.47 else G.BG("A1d",lambda:grip5(bg1(),405,150)); K=kadro(im,KAM_A); w=u-KAB
    if w<0: n=17 if u<.20 or u>=.42 else 6; R.piesk(K,n,H,R.kilpa(R.FT(n,H),(147,999),R.U),lag=-4*math.cos(u*7))
    elif w<PAL: h,P=virsus(w+1e-3); R.piesk(K,17,h,P,rot=RT(w),lag=-14*w/.3)
    else: h,P=virsus(w,18,DX8*es((w-PAL)/(KRI-PAL))); R.piesk(K,18,h,P,rot=-2,lag=-14*w/.3)
    return K.out()
_s=inspect.getsource(F8.s2); a_=_s.index("    if f<1.0:"); b_i=_s.index("    if t<N[\"krato\"]:"); exec((_s[:a_]+"    im=UZ(im,u)\n"+_s[b_i:]).replace("def s2(","def s2v("),vars(F8)); s2v=F8.s2v
def uz(im,u):
    """paleista virvė krinta už jo"""
    P=viena(KRI+u) if u<.7 else None
    return pt(im,lambda c:(c.rectangle(0,552,1080,1400),c.clip(),R.kutas(c,*P[0],0,-8),R.kutas(c,*P[-1],0,8),R.virve(c,P))) if P else im
F8.UZ=uz
def pagauna(u): return s2v(N["grab"]+u)                      # u nuo sugriebimo
# ---------- tv_1: spragt, tamsu; jis sustingsta pakėlęs ranką, akys į langą, tik tada krinta
TAMS=.30
@G.b.once
def moja_akys():
    p,f=F8_moja(); p=p.copy(); h,w=p.shape[:2]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.scale(f,f)
    for (x0,y0,x1,y1),(px,py,r) in AKYS:
        c.save(); c.translate((x0+x1)/2,(y0+y1)/2); c.scale((x1-x0)/2,(y1-y0)/2); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip(); c.rectangle(x0,y0,x1-x0,y1-y0); c.set_source_rgb(.97,.95,.93); c.fill(); c.arc(px,py,r,0,7); c.set_source_rgb(.09,.06,.06); c.fill(); c.restore()
    s.flush(); b_=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); al=b_[...,3:]/255; return np.dstack([p[...,:3]*(1-al)+b_[...,:3]*p[...,3:],p[...,3:]]).astype(np.float32),f
import cairo; F8_moja=F8.moja; AKYS=[((96.3,58.,105.8,65.8),(103.,62.,3.5)),((118.5,57.2,133.6,65.6),(129.2,61.6,4.1))]
def tamsoje(u):
    F8.moja=moja_akys if u>.10 else F8_moja; im=G.BG("DVt",lambda:K4.det(213,tv0(),{(1,3),(2,3)},k=.345)).copy(); q=vaizdas(F8.stovi8(im,0,-2.2,0,0,True),*DU)[0]; F8.moja=F8_moja; return q
def krinta10(u):
    F8.moja=moja_akys; q=dantistas9(u); F8.moja=F8_moja; return q
# po spragt televizorius lieka išjungtas visur
tv_senas=b.tv_pic; ISJ=[False]; _t0=tv0
TVO=None
def tv_pic10(x=None): return TVO.copy() if ISJ[0] and x is None else tv_senas(x)
TVO=np.asarray(_t0()).copy(); TVO[...]=np.float32((26,18,16)+((1,) if TVO.shape[-1]==4 else ())) ; b.tv_pic=tv_pic10
def su_tv(f,isj=True):
    def g(t): ISJ[0]=isj; return f(t)
    return g
# ---------- ledge_1: atsispyrimas nuo dantisto palangės: pritūpia, susispaudžia, išsitiesia, tada susirietęs skrenda
JP=N["jump"]
def suolis(t):
    """t – v8 laiku; tarp JP-.34 ir JP+.07"""
    v=t-JP; S4=SL(4); o=(225 if int((t-N["open"])/.16)%4<3 else 226) if v<-.06 else 224; im=G.BG(("F",o),lambda:K4.o4(o,{224:70,225:70,226:82}[o])).copy()
    if v<-.24: n,x,y,r=4,NUSX,S4+2,0
    elif v<-.06: n,x,y,r=13,NUSX-2*cl((v+.24)/.12),S4+3+5*es((v+.24)/.12),3
    elif v<.0: n,x,y,r=2,NUSX-8,S4+1,8
    else: n,x,y,r=1,NUSX-16-120*v,S4-16-330*v,10
    im=leidziasi(im,n,x,y,r)
    if 0<=v: im=dulkes(im,NUSX,S4+1,v,.8)
    q,x0,y0,k=vaizdas(im,*KAM_O); return zodis(q,x0,y0,k,"Open wide!",470,300,540,180,96,P4b.lamp226(12.56+t-N["otto"])) if t<N["otto"]+1.78 else q
# ---------- paskutiniame vaizde Pam puodelis tuščias: garų nebėra
for m_ in list(sys.modules.values()):
    if callable(getattr(m_,"steam",None)): m_.steam=lambda c,t:None
# ---------- visas filmas: (senas nuo, iki) v8 laiku arba (naujas planas, trukmė); nuo spragt televizorius visur išjungtas
def nuo(a,isj): return lambda u:(ISJ.__setitem__(0,isj),[q for q in F8.PL8 if a+u>=q[0]-1e-6][-1][1](a+u))[1]
def nauj(f,isj): return lambda u:(ISJ.__setitem__(0,isj),f(u))[1]
SEG10=[(nuo(0.,False),.93),(nauj(rope3,False),KAB+KRI),(nauj(pagauna,False),N["let"]-N["grab"]),(nauj(palange9,False),CRK),(nauj(trakst9,False),TR),(nuo(N["snap"],False),N["dark"]-N["snap"]),(nauj(tamsoje,True),TAMS),(nauj(krinta10,True),DL),
 (nuo(N["otto"]+.48,True),JP-.34-N["otto"]-.48),(nauj(lambda u:suolis(JP-.34+u),True),.41),(nuo(JP+.07,True),N["push"]+.16-JP-.07),(nauj(krepsys9,True),BL),(nuo(N["perf"],True),N["end"]-N["perf"])]
PR10=[sum(d for _,d in SEG10[:i]) for i in range(len(SEG10)+1)]; LEN10=PR10[-1]
def kadras_t(t):
    i=max(j for j in range(len(SEG10)) if t>=PR10[j]-1e-6); return np.asarray(SEG10[i][0](t-PR10[i])).clip(0,255).astype(np.uint8)
frame=lambda n:kadras_t(n/30+1e-4)
if __name__=="__main__" and AR10: a,z=(int(x) for x in AR10[1].split("-")); BU.rasyk(frame,AR10[0],a,min(z,int(round(LEN10*30))))
