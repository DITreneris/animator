# DJ Jay 2: Flora pavydi. python3 filmas2.py [kadrai]  – su argumentu tik kontroliniai kadrai
import sys,os,json,subprocess; from keliai import J1,J2
import jaymod as JM, soundfile as sf
MN2='if __name'+'__'; exec(open(J2+'uz3.py').read().split('\n'+MN2)[0])
from PIL import ImageDraw,ImageFont; import PIL.Image as PI
FPS=24; BT=.5262; V={k:v for k,v in np.load(J2+'voices/balsai.npz').items()}; ln=lambda k:len(V[k])/24000
f_=lambda t:round(t*FPS)/FPS; ease=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
# ---------- laikai
for k_,j_ in dict(eyes=1,eyesF=0,dress=0,apron=0,nob=0,than=0,five=1,two=0,lunch=0).items(): V[k_]=np.load(J2+'voices/balsai3_v.npz')[f'{k_}#{j_}']
V['not']=np.load(J2+'voices/balsai3_v.npz')['not#0']
for k_,j_ in dict(eyesF=1,apron=2,lunch=0,diva=0).items(): V[k_]=np.load(J2+'voices/balsai4_v.npz')[f'{k_}#{j_}']
_a1=np.load(J2+'voices/balsai4_v.npz')['apron#1']; V['apron']=np.pad(_a1,(0,max(0,len(V['apron'])-len(_a1))))
V['today']=np.load(J2+'voices/balsai5_v.npz')['today#1']; V['hit']=np.load(J2+'voices/balsai5b_v.npz')['hit#4']
V['one']=np.load(J2+'voices/balsai6_v.npz')['one#1']
A={'diva':.06}; SN0=.5; tF0=f_(.9); tJ=f_(2.0); t1=f_(3.42); A['today']=t1+.08; tH=f_(A['today']+ln('today')+.0); A['hit']=tH+.02; tFr=f_(A['hit']+ln('hit')+.02); tBg=f_(tFr+.62); A['bug']=tBg+.06; tC=f_(A['bug']+ln('bug')+.03); C0=15.5*BT; OFF=C0-tC; tE=f_(tC+9.5*BT)
A['eyes']=tE+.06; tEr=f_(A['eyes']+ln('eyes')*.55); tEb=tEr+22/FPS; tFE=tEb+24/FPS; A['eyesF']=tFE+.38; tN=f_(A['eyesF']+ln('eyesF')+.1); A['not']=tN+.05; tW=f_(A['not']+ln('not')+.02); tM1=f_(tW+.56); SN1=tM1+.13; tB1=f_(tM1+.5); tD=f_(tB1+.5)
A['dress']=tD+.05; tDr=f_(A['dress']+ln('dress')*.6); tDw=tDr+36/FPS; tA=tDw+28/FPS; A['apron']=tA+.36; tNb=f_(A['apron']+ln('apron')+.12); A['nob']=tNb+.05; tBe=f_(A['nob']+ln('nob')*.86); tTh=f_(A['nob']+ln('nob')+.84); A['than']=tTh+.05; tBl=f_(A['than']+ln('than')+.02); tK1=f_(tBl+30/FPS); tK2=tK1+13/FPS; tK3=tK2+8/FPS; tP=tK3+6/FPS
tS=f_(tP+.75); A['five']=tS+.3; SL=f_(max(A['five']+ln('five')+.38,tS+2.05)); tL=SL+14/FPS; CN=[tL+.27,tL+.49,tL+.71]; A['two']=CN[2]+.2; tG=f_(A['two']+ln('two')+.08); tO=f_(tG+.8); A['one']=tO+.16; CN.append(tO); A['lunch']=A['one']+ln('one')+.3; SE=f_(A['lunch']+ln('lunch')+.16); tZ=f_(SE+.25); END=tZ+12/FPS
bk=lambda x:f_(tC+x*BT); CUTS=[(bk(4),bk(5),0),(bk(7.5),bk(8.5),1),(tK1,tK2,2),(tK2,tK3,3),(tK3,tP,4)]; GR_={2:.6,3:1.,4:1.35}; SNIP=[SN0,SN1]+[a+.13/GR_.get(p,1.) for a,b,p in CUTS]+[SL,SE]; TON=[1,1,.95,1.05,.9,1.12,1.36,1,.85]
print({k:round(v,2) for k,v in A.items()},'END',round(END,2),'lapelis',round(SL,2))
ENV={k:np.array([np.sqrt((v[int(i*1000):int(i*1000)+1500]**2).mean()) if i*1000<len(v) else 0 for i in range(int(len(v)/1000)+2)]) for k,v in V.items()}
def bur(k,t):                                                   # burnos lygis 0..1 arba None
    u=t-A[k]; e=ENV[k]; i=int(u*FPS)//2*2
    return None if u<-.02 or i>=len(e) or u>ln(k)-.05 else float(e[i:i+2].mean()/e.max())
def jm(k,t): r=bur(k,t); return 'M' if r is None or r<.14 else 'mazas' if r<.34 else 'E' if r<.55 else 'AA' if r>.85 else 'O' if int(t*4)%2 and k in('two','one','nob','not','bug') else 'A'
# ---------- Jay: žvaigždės akyse su mūsų burnomis
_f0=JM.lenta.face; _fc={}
def veidas_j(f):
    if isinstance(f,str) and f.startswith('*'):
        if f not in _fc:
            b=_f0(f'1+{f[1:]}' if f[1:]!='-' else 'v2_06').astype(np.float32); s=cv2.imread('bib/v2_06.png').astype(np.float32); k=KSR; m=np.zeros(b.shape[:2],np.float32); cv2.fillPoly(m,[np.int32([(150*k,225*k),(425*k,225*k),(425*k,415*k),(330*k,440*k),(245*k,440*k),(150*k,415*k)])],1); m=cv2.GaussianBlur(m,(0,0),4)[...,None]; _fc[f]=(b*(1-m)+s*m).clip(0,255).astype(np.uint8)
        return _fc[f]
    return _f0(f)
JM.lenta.face=veidas_j; JM.pozos.face=veidas_j
_vj=JM.lenta.face
def veidas_k(f):                                                # '#v4_16:m' – akys iš bibliotekos, burna visada mūsų švari
    if isinstance(f,str) and f.startswith('#'):
        if f not in _fc:
            n_,m_=f[1:].split(':'); b=_f0('1+'+m_).astype(np.float32); s=(cv2.imread(f'bib/{n_}.png') if n_!='1' else _f0('1+-')).astype(np.float32); s=s if s.shape==b.shape else cv2.resize(s,(b.shape[1],b.shape[0])); k=KSR; m=np.zeros(b.shape[:2],np.float32); cv2.fillPoly(m,[np.int32([(150*k,225*k),(425*k,225*k),(425*k,382*k),(332*k,385*k),(322*k,404*k),(256*k,404*k),(246*k,385*k),(150*k,382*k)])],1); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; _fc[f]=(b*(1-m)+s*m).clip(0,255).astype(np.uint8)
        return _fc[f]
    return _vj(f)
JM.lenta.face=veidas_k; JM.pozos.face=veidas_k
KZ=lambda z,cx=456,cy=1235:(335-cx/z,1172-cy/z,z)
KJ={'today':KZ(1.6),'hit':KZ(1.66,462),'bug':KZ(1.72,470),'eyes':KZ(1.85,480),'not':KZ(2.0,490),'dress':KZ(2.15,500),'nob':KZ(2.3,515),'than':KZ(2.55,530)}; FJ={'today':'#1','not':'#v3_10','dress':'#v4_16','nob':'#v2_01','than':'#v4_16'}
KT=(20,480,1.7)
def tvj(f,P=(0,0,0,1,0),cap=None,cl=None):                      # Jay televizoriuje; eilutė ekrano apačioje, viena eilė
    k=(f,tuple(round(p,1) for p in P),cap)
    if k not in _tv:
        if len(_tv)>30: _tv.pop(next(iter(_tv)))
        a=JM.gyvas(f,k[1],KT,sof(8.2))[610:1265]
        if cap:
            p=PI.fromarray(a[...,::-1]); d=ImageDraw.Draw(p); s=100
            while d.textlength(cap,font=INT(s))>880: s-=4
            w=d.textlength(cap,font=INT(s)); x0,y0=540-w/2-52,500; d.rectangle((x0,y0,540+w/2+36,y0+128),fill='#fdf6e3'); d.rectangle((x0,y0,x0+20,y0+128),fill='#d8232a'); b=d.textbbox((0,0),cap,font=INT(s)); d.text((540-w/2,y0+64-(b[1]+b[3])/2),cap,font=INT(s),fill='#241a16'); a=np.array(p)[...,::-1]
        _tv[k]=a
    return _tv[k]
_tv={}; INT=lambda s:F(int(s))
# ---------- parduotuvė
_w=fonas(np.full((655,1080,3),255,np.uint8)); _b=fonas(np.zeros((655,1080,3),np.uint8)); TM=(cv2.absdiff(_w,_b).max(2)>128); ys,xs=np.where(TM); TB=(ys.min(),ys.max()+1,xs.min(),xs.max()+1)
SH={}
def shop2(cut=(),tv=None):
    c=tuple(sorted(cut))
    if c not in SH: SH[c]=nukirpta(_b,c)
    a=SH[c].copy()
    if tv is not None:
        y0,y1,x0,x1=TB; h,w=y1-y0,x1-x0; q=max(w/tv.shape[1],h/tv.shape[0]); v=cv2.resize(tv,(int(np.ceil(tv.shape[1]*q)),int(np.ceil(tv.shape[0]*q))),interpolation=cv2.INTER_AREA); ox=(v.shape[1]-w)//2; v=v[v.shape[0]-h:,ox:ox+w]; m=TM[y0:y1,x0:x1]; a[y0:y1,x0:x1][m]=v[m]
    return a
HB={0:(486,560,592,622),1:(660,556,756,616),2:(822,560,926,622),3:(990,564,1080,632),4:(780,1216,908,1274)}
def galvos(i):                                                  # nukirptų žiedų sluoksnis
    x0,y0,x1,y1=HB[i]; d=(cv2.absdiff(_b,nukirpta(_b,(i,))).max(2)>14).astype(np.uint8); m=np.zeros_like(d); m[y0:y1,x0:x1]=d[y0:y1,x0:x1]; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); L=np.dstack([_b,(cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)*255).astype(np.uint8)]); L=L.astype(np.float32); L[...,:3]*=L[...,3:]/255; return L.clip(0,255).astype(np.uint8)
GL={i:galvos(i) for i in HB}
# Floros veidai P erdvėje: sritys akims ir burnai
Mg=np.float32([[kk,0,ax-400/S1],[0,kk,ay-425/S1]]); _al=lambda Q:cv2.warpAffine(Q[...,:3],np.float32([[1,0,-DX],[0,1,-DY]]),(PW,PH))
gp=lambda G:cv2.warpAffine(G,Mg,(PW,PH),flags=cv2.INTER_AREA)
def reg(fn,b=4): m=np.zeros((2576,1449),np.uint8); fn(m); return cv2.GaussianBlur(cv2.warpAffine(m,Mg,(PW,PH)),(0,0),b).astype(np.float32)[...,None]/255
MA=reg(lambda m:cv2.fillPoly(m,[np.int32([(296,930),(330,800),(790,800),(805,1000),(780,1100),(560,1125),(310,1118),(285,1040)])],255)); MB_=reg(lambda m:cv2.ellipse(m,(545,1215),(158,100),0,0,360,255,-1))
P4_=poza_n(4); _r4=cv2.matchTemplate(g(P4_)[300:760,400:1300],g(P)[380:680,540:1140],cv2.TM_CCOEFF_NORMED); _,mv4,_,ml4=cv2.minMaxLoc(_r4); D4=(400+ml4[0]-540,300+ml4[1]-380); print('4 poza sutampa',round(mv4,3))
EYE={'pav':gp(G4),'sal':gp(G3),'pik':gp(GR),'lai':cv2.warpAffine(P4_[...,:3],np.float32([[1,0,-D4[0]],[0,1,-D4[1]]]),(PW,PH))}; MOU={'M':gp(G4),'E':gp(GR),'A':_al(P8)}
_ff={}
def flo(e,m,roz=True):
    k=(e,m,roz)
    if k not in _ff:
        L=P.copy(); x=L[...,:3].astype(np.float32); x=x*(1-MA)+EYE[e]*MA; x=x*(1-MB_)+MOU[m]*MB_; L[...,:3]=x.clip(0,255).astype(np.uint8); L=L if roz else kaukes(L,ZIED)[1]; _ff[k]=warp(L,S,FX,FY,ax=ax/PW,ay=ay/PH)[0]
    return _ff[k]
def fm(k,t): r=bur(k,t); return 'M' if r is None or r<.2 else 'E' if r<.5 else 'A'
def judink(L,rot=0,dx=0,dy=0,sy=1.,piv=(290,1900)):
    if not (rot or dx or dy or sy!=1): return L
    M=cv2.getRotationMatrix2D(piv,-rot,1); M[1]*=1; T=np.float32([[1/ sy**.5,0,piv[0]*(1-1/sy**.5)],[0,sy,piv[1]*(1-sy)],[0,0,1]]); M=(np.vstack([M,[0,0,1]])@T)[:2]; M[:,2]+=[dx,dy]; return cv2.warpAffine(L,M,(1080,1920),flags=cv2.INTER_LINEAR)
ZL=warp(zied,S,800,1200,ax=zc[0]/PW,ay=zc[1]/PH)[0]             # rožės žiedas, centras (800,1200)
def krenta(f,x,y,r,s=1.,L=None,c=(800,1200),sh=(8,9)): M=cv2.getRotationMatrix2D(c,-r,s); M[:,2]+=[x-c[0],y-c[1]]; put(f,cv2.warpAffine(ZL if L is None else L,M,(1080,1920)),sh=sh,op=.18,rim=False)
STALAS=[(655,1412,-60),(740,1404,100),(955,1410,40),(1035,1404,-20),(600,1418,30),(698,1362,15),(995,1358,75),(690,1424,120),(780,1424,-30),(1010,1428,10),(905,1426,60),(640,1352,-95),(745,1346,50),(1050,1350,-60)]
def pard(cut,tv,Lf,n=0,kr=None):
    f=shop2(cut,tv).astype(np.float32)
    for x,y,r in STALAS[:n]: krenta(f,x,y,r,.75)
    if Lf is not None: put(f,Lf,sh=(12,14),op=.18,rim=False)
    if kr: krenta(f,*kr)
    return f.clip(0,255).astype(np.uint8)
_bu={}
def burbF(im,key,txt,chin,hd,avoid):                            # burbulas po smakru, stovi vietoje
    if key not in _bu: b=say(im,txt,chin,hd,avoid,key); m=cv2.morphologyEx((cv2.absdiff(im,b).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _bu[key]=(b,m[...,None])
    b,m=_bu[key]; return np.where(m>0,b,im)
CH=(290,1186); HD=(290,985,190); AVF=[(560,1040,800,1500)]
# ---------- stambiai: rožė ir žirklės (makro iš flora3, sluoksniai atmintyje)
def _bgm(): bg=fonas(MOJ)[1000:1420,20:256]; bg=cv2.GaussianBlur(cv2.resize(bg,(1449,2576),interpolation=cv2.INTER_CUBIC),(0,0),3).astype(np.float32); a=cv2.warpAffine(be[...,3],np.float32([[1,0,14],[0,1,16]]),(1449,2576))[...,None]/255*.18; return (ov(bg*(1-a),be))[860:1970,800:1449]
_BM=_bgm(); cr=lambda q:q[860:1970,800:1449]
def makro2(kz,roz=(0,0,0),z=1.,lap=None,push=0):
    o=_BM.copy(); o=ovp(o,cr(suk(APA,P1V,18-12*kz,PV[0]-P1V[0],PV[1]-P1V[1]))); o=ovp(o,cr(suk(VIR,P1V,18+18*kz,PV[0]-P1V[0],PV[1]-P1V[1]))); o=ov(o,cr(ZIRK)); dx,dy,r=roz
    if dy<900: o=ovp(o,cr(suk(ROZE,(1215,1230),r,dx,dy)))
    s=1.8*z; M=np.float32([[s,0,540-(1130-800)*s],[0,s,900-(1390-860)*s+push]]); im=cv2.warpAffine(o.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if lap: f=im.astype(np.float32); krenta(f,*lap,L=LAP,c=LC); im=f.clip(0,255).astype(np.uint8)
    return im
def snip_m(u):                                                  # u nuo kirpčio: žirklės susiveda per 2 kadrus, žiedas pašoka ir krenta
    if u<-.12: return 0.001-.12*ease((u+.6)/.45),(0,0,0)
    if u<0: return -.12+1.12*(u+.12)/.12,(0,0,0)
    v=u; return 1.,(150*v,-330*v+1150*v*v,95*v)
# ---------- lentyna stambiai: ranka iš kairės, žiedai pašoka
FL2=F0[:,::-1]; 
def rank_l(uz): f,r=flora2(uz); return np.ascontiguousarray(r[:,::-1])
_rk={}
def lentyna(i,u):
    x0,y0,x1,y1=HB[i]; cxx,cy=(x0+x1)/2,y1+2; z=2.0; X0=float(np.clip(cxx-290,0,540)); Y0=cy-430
    kz=0. if u<.05 else min(1.,(u-.05)/.08); kz=round(kz*2)/2
    a=shop2(set(DONE.get(i,()))|{i},tvj('*AA')).astype(np.float32); T=u-.13
    L=GL[i]; dy=0 if T<0 else -520*T+1500*T*T; r=0 if T<0 else 160*T; dx=0 if T<0 else 90*T; M=cv2.getRotationMatrix2D((cxx,(y0+y1)/2),-r,1); M[:,2]+=[dx,dy]; put(a,cv2.warpAffine(L,M,(1080,1920)),sh=(5,6) if T>=0 else None,op=.18,rim=False)
    im=cv2.warpAffine(a.clip(0,255).astype(np.uint8),np.float32([[z,0,-X0*z],[0,z,-Y0*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if kz not in _rk: _rk[kz]=rank_l(kz)
    R_3=_rk[kz]; px,py=1448-251,1077; s=1.5 if i==3 else 1.12; tx,ty=(cxx-X0)*z-(205 if i==3 else 150)-30*(1-ease(u/.06)),(cy-Y0)*z+(130 if i==3 else 92); Mr=cv2.getRotationMatrix2D((px,py),-52,s); Mr[:,2]+=[tx-px,ty-py]; p=R_3.astype(np.float32); p[...,:3]*=p[...,3:]/255; f=im.astype(np.float32); put(f,cv2.warpAffine(p,Mr,(1080,1920),flags=cv2.INTER_LINEAR).clip(0,255).astype(np.uint8),sh=(12,14),op=.2,rim=False); return f.clip(0,255).astype(np.uint8)
DONE={0:(),1:(0,),2:(0,1),3:(0,1,2),4:(0,1,2,3)}
# ---------- studija: Flora iškyla, lapelis
K3=(80,255,1.36); _st={}
XX=lambda x:(x-K3[0])*K3[2]; YY=lambda y:(y-K3[1])*K3[2]; CUT=int(YY(1398)); WC=np.zeros((1920,1080),np.uint8); WC[:CUT]=255
b_=studio(None,on=True,cl=sof(8.2),bright=True); b_[1400:1484,0:30]=b_[1400:1484,31:32]; BG3=cam(b_,*K3).astype(np.float32)
def P8g(im_g):                                                  # P8 erdvė -> F2 piešinio erdvė (apversta)
    s=590/670*1449/1080; o=1449/1080; M=np.float32([[-s,0,640*o+s*((PW-1)-(PW-884))],[0,s,640*o-790*s]]); return cv2.warpAffine(im_g,M,(1449,2576),flags=cv2.INTER_LINEAR)
_sh=lambda im:cv2.warpAffine(im,np.float32([[1,0,DX],[0,1,DY]]),(PW,PH))
MB2=P8g(_sh(MB_[...,0]))[...,None]; MOU2={'E':P8g(_sh(MOU['E'])),'A':P8g(P8[...,:3])}
def fl3(uz,m='M'):
    k=('F',uz,m)
    if k not in _st:
        f,r=flora2(uz)
        if m!='M': f=f.copy(); f[...,:3]=(f[...,:3]*(1-MB2)+MOU2[m]*MB2).clip(0,255).astype(np.uint8)
        T=lambda L:warp(L,.5415,858,YY(1172)-549,ax=862/1449,ay=900/2576)[0]; _st[k]=(T(f),T(r))
    return _st[k]
def jy3(f,lapas):
    k=('J',f,lapas)
    if k not in _st: _st[k]=jay2(f,XX(335),YY(1172),K3[2],lapas)
    return _st[k]
JM.lenta.jay=JM.lenta.jay; lenta.face=veidas_k
LC=(525,int(YY(1172)-554)); LAP=jay2('v2_06',XX(335),YY(1172),K3[2])[1].clip(0,255).astype(np.uint8)
_ly,_lx=np.where(LAP[...,3]>128); _i=_ly>_ly.max()-6; LB=(float(_lx[_i].mean()),float(_ly.max())-4); LAPB=cv2.warpAffine(LAP,cv2.getRotationMatrix2D(LB,0,1.2),(1080,1920),flags=cv2.INTER_CUBIC); LX,LY=.2*(LC[0]-LB[0]),.2*(LC[1]-LB[1]); print('lapelio pagrindas',LB,LC)
def stud(f,uz,lapas,rise=0.,m='M',Pj=(0,0,0),Pf=(0,0),kr=None,n=5,sk=None):
    im=BG3.copy(); cl=lambda L:(L.__setitem__(slice(CUT,None),0),L)[1]
    if rise<900:
        a,r=fl3(uz,m); M=np.float32([[1,0,Pf[0]],[0,1,Pf[1]+rise]]); a=cl(cv2.warpAffine(a,M,(1080,1920))); r=cl(cv2.warpAffine(r,M,(1080,1920))); put(im,a,sh=(17,17),op=.2,rim=False,clip=WC)
    J,_=jy3(f,False); J=J.copy(); M=cv2.getRotationMatrix2D((XX(335),CUT),-Pj[0],1); M[:,2]+=[Pj[1],Pj[2]]
    if lapas: J=J.astype(np.float32)*(1-LAPB[...,3:]/255.)+LAPB; J=J.clip(0,255).astype(np.uint8)
    J=cl(cv2.warpAffine(J,M,(1080,1920))); put(im,J,sh=(17,17),op=.2,rim=False,clip=WC)
    if rise<900: put(im,r,sh=(8,9),op=.18,rim=False,clip=WC)
    if kr: krenta(im,kr[0]+LX,kr[1]+LY,kr[2],1.2,L=LAP,c=LC)
    for g_n,w,x,y in (('mix',490,440,1484),('mic_c',172,150,1478),('dry',178,778,1466),('plastic',178,898,1484)):
        if g_n not in _st: _st[g_n]=warp(G_(g_n),w/G_(g_n).shape[1]*K3[2],XX(x),YY(y),ax=.36 if g_n=='dry' else .5,flip=g_n=='dry')[0]
        put(im,_st[g_n],sh=(10,9),op=.2,rim=False)
    im=im.clip(0,255).astype(np.uint8); return JM.panel2(im,n,sk) if n is not None else im
_rg=BG3[820:1120,440:612]; _md=np.median(_rg.reshape(-1,3),0); _mk=(np.abs(_rg-_md).max(2)>5).astype(np.uint8); _rg[cv2.dilate(_mk,np.ones((5,5),np.uint8))>0]=_md      # sienos įtrūkimas už žirklių
def ast(im): return cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.2),-.35,0)
def du(f,uz,e,m,Pj,n,txt=None,who=None,kr=None,sk=None,Pf=0,zz=0.):      # abu veidai: Flora nuleista, kad būtų vienam aukštyje
    AKYS_[0]=e; z=1.2; cx,cy=575,920; SF=(-10,110+Pf); im=stud(f,uz,False,m=m,Pj=Pj,Pf=SF,kr=kr,n=None); im=JM.panel2(ast(kam(im,z+zz,cx,cy)),n,sk); q=lambda x,y:(int((x-cx)*z+540),int((y-cy)*z+900))
    if txt:
        c=q(852,int(YY(1172)-549+212)+110) if who=='F' else q(XX(335)-20,YY(1172)); im=burbF(im,'du'+txt,txt,c,(c[0],c[1]-(200 if who=='F' else 260),185 if who=='F' else 230),[])
    return im
def cikst(f,uz,lapas,Pj,kr=None): return ast(kam(stud(f,uz,lapas,Pj=Pj,kr=kr,n=None),1.75,480,780))
def lapelis(u):                                                 # čik, pašoka, pakimba, siūbuodamas krenta
    if u<.14: q=u/.14; return (LC[0]+34*q,LC[1]-75*ease(q),40*q)
    if u<.55: q=u-.14; return (LC[0]+34+10*np.sin(q*9),LC[1]-75+6*np.sin(q*7),40+10*np.sin(q*8))
    q=u-.55; return (LC[0]+44+75*np.sin(q*4.6),LC[1]-75+330*q+170*q*q,40+55*np.sin(q*4.6+.6))
# ---------- kadras
CV=cv2.VideoCapture(J2+'local/Bug_in_My_Sobriety_FINAL_1080.mp4'); _cv=[None,None]
def klip(t):
    k=int(round(t*24))
    if _cv[0]!=k:
        if _cv[0]!=k-1: CV.set(1,k)
        _cv[1]=CV.read()[1]; _cv[0]=k
    return _cv[1]
def jpl(im,u):                                                  # „DJ JAY!“ skydelis
    f=im.astype(np.float32); put(f,layer(lambda c:rr(c,48,238,840,196,16,'#fdf1d3')),sh=(10,12),op=.22,rim=False); p=PI.fromarray(f.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(p); s=int(104*(1+.14*np.exp(-u*11))); b=d.textbbox((0,0),'DJ JAY!',font=F(s)); t='THE LUNCH BREAK'; d.text((468-d.textlength(t,font=F(38))/2,252),t,font=F(38),fill='#215c41'); d.text((468-(b[0]+b[2])/2,368-(b[1]+b[3])/2),'DJ JAY!',font=F(s),fill='#1f2a44'); return np.array(p)[...,::-1]
def pp(u,d=2*BT,g=.13): k=int(np.floor(u/d+1e-6)); a=1. if k%2 else -1.; return a if k==0 else -a+2*a*ease((u-k*d)/g)      # stovi, tada greitai persiima į kitą pozą
beat=lambda t:np.exp(-(((t+OFF)/BT)%1)*4.5)
def jkal(k,t,a,f0,K,cl,txt,sg=1):
    K=KJ[k]; f0=FJ.get(k,'*'); fm_=lambda m:'*'+m if f0=='*' else f0+':'+m
    u=t-a; r=bur(k,t) or 0; g_=ease(u/.2); m=jm(k,t); im=JM.gyvas(fm_('mazas' if m=='M' and u>.1 and f0!='#1' and r>.05 else m),(sg*3*g_-1.6*ease((u-.5)/.12),sg*6*g_,14*r-6*g_,1+.05*g_+.02*r,sg*1.2*g_),K,cl,None,None); b,mb=JM.burb(K,txt,cl,None,None,fm_('M')); return np.where(mb>0,b,im)
exec(open(J2+'veidai4.py').read())
def _mir():                                                     # užmerktos akys: oda ir blakstienų lankas
    a=W8.copy(); c=a[835:855,835:845].mean((0,1))
    for cx in(755,925): a=el(a,(cx,830),(60,62),c); a=a.astype(np.uint8).copy(); cv2.ellipse(a,(cx,822),(52,30),0,8,172,(28,30,40),12,cv2.LINE_AA); a=a.astype(np.float32)
    return a
EYE['mir']=_mir(); FL4={}
def galva(L,r=0,dx=0,px=290,w=245,y0=1195,y1=1335):               # galva palinksta per kaklą, kūnas ir rankos lieka
    if abs(r)<.05 and abs(dx)<.3: return L
    x,y=_XY; k=(1-ez((y-y0)/(y1-y0)))*(1-ez((np.abs(x-px)-w)/70)); t=np.deg2rad(-r)*k; c,s_=np.cos(t),np.sin(t); X=x-px-dx*k; Y=y-1235.
    return cv2.remap(L,(c*X-s_*Y+px).astype(np.float32),(s_*X+c*Y+1235.).astype(np.float32),cv2.INTER_LINEAR)
EYT=152/24+.002; _XY=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32)); ez=lambda q:(lambda z:z*z*(3-2*z))(np.clip(q,0,1))
ZW=lambda im,z=1.15:kam(im,z,514.6,783); ZC=lambda im,z=1.75:kam(im,z,345,1010); ZA=lambda im:kam(im,1.15,514.6,850); TVx=lambda t,m='*AA':tvj(m,(2.5*pp(t),6*pp(t),0,1,0))
osc=lambda u,f,d:np.sin(2*np.pi*f*u)*np.exp(-u*d)
def dz(t,a,f0,cl): g_=ease((t-a)/.18); return JM.gyvas(f0,(-7*g_,-16*g_,10*g_,1.03,-2.2*g_),KZ(1.78,475),cl)
def kadras2(i):
    t=i/FPS+1e-6; bt=beat(t)
    for a,b,p in CUTS:
        if a<=t<b: return lentyna(p,(t-a)*GR_.get(p,1.))
    if t<tF0:
        kz,rz=snip_m(t-SN0); hit=np.exp(-(t-SN0)*14) if t>=SN0 else 0; return makro2(kz,rz,1+.035*ease(t/.5)+.02*hit,push=10*hit*np.sin(t*90))
    if t<tJ:                                                    # šypsena dingsta: grėsmė
        u=t-tF0; h=ease((u-.12)/.12); return ZC(pard((),tvj('*-'),galva(judink(flo('sal' if u<.12 else 'mir' if u<.17 else 'pav','M' if u<.17 else 'T',False),0,0,0,1-.02*osc(u,3,6)),4-9*h-3*ease((u-.62)/.1))),1.72+.10*ease(u/1.1))
    if t<t1: u=t-tJ; w=pp(u,.706,.12); return jpl(JM.gyvas('v3_08',(4*w,8*w,16*np.exp(-(u%.706)*6),1,1.2*w),JM.K6,sof(2.2)),u)
    if t<tH: return jkal('today',t,t1,'*',JM.K6,sof(2.2),'Today we are watching...')
    if t<tFr: return jkal('hit',t,tH,'*',JM.K6,sof(2.2),"Sofía's new hit!",-1)
    if t<tBg:                                                   # niūniuoja, išgirsta vardą, sustingsta
        u=t-tFr; q=u-.17; L=flo('sal' if q<0 else 'mir' if q<.05 else 'sust','M' if q<.05 else 'T'); L=judink(L,0,0,0,1+(.035*np.exp(-q*9)*np.cos(q*26) if q>0 else 0)); return ZW(pard((),TVx(t),galva(L,-4 if q<0 else -4+8*ease(q/.09))),1.15+.02*ease(u/.7))
    if t<tC: return jkal('bug',t,tBg,'*',JM.K6,sof(6.4),'Bug in My Sobriety!',-1)
    if t<tE:                                                    # daina: Sofía, Jay ištirpsta, Flora stingsta
        q=max(x for x in (0,2,3,4,5,6.5,7.5,8.5) if t>=bk(x)-1e-4)
        if q<2: return klip((196+int((t-tC)*FPS*.74+.01))/24+.002)
        if 2<=q<3: return dz(t,bk(2),'*E',sof(6.4))
        if 3<=q<4: u=t-bk(3); return ZC(pard((),tvj('*-'),galva(flo('mir' if .2<u<.27 else 'sust','T'),4)),1.75+.05*u)
        if 6.5<=q<7.5: u=t-bk(6.5); return ZC(pard((0,),tvj('*-'),galva(flo('sust' if u<.14 else 'pav','T'),4-9*ease((u-.12)/.14)),1),1.8+.05*u)
        if 5<=q<6.5: return klip(1.25+t-bk(5))                     # Sofía stambiai su pavadinimu
        if q>=8.5: return klip((128+min(12,int(round((t-bk(8.5))*FPS))))/24+.002)                      # jos akys: iškart po to „Oh, those eyes!“
        return klip(t+OFF)
    if tEr<=t<tFE:                                              # jos akys: stambiai veidas, tada juosta – žvilgsnis į šoną
        if t<tEb: k=(t-tEr)*FPS; z=2.45+.012*k; return kam(klip((65+min(9,int(k*.45+.01)))/24+.002),z,393,900-290/z)
        k=(t-tEb)*FPS; return kam(klip((152+min(12,int(k*.54+.01)))/24+.002),1.0,540,900)
    if t<tFE: return jkal('eyes',t,tE,'*',JM.K6,sof(6.4),'Oh, those eyes!')
    if t<tN:                                                    # blakstienos, tada išplečia akis
        u=t-tFE; r=bur('eyesF',t) or 0; e='wid' if u<.08 else 'mir' if int((u-.08)*FPS)//3%2==0 and u<.33 else 'wid'; m=fm('eyesF',t) if u>.36 else 'M'; g_=ease(u/.3)
        im=ZC(pard((0,1),tvj('*-'),galva(judink(flo(e,m),0,0,0,1+.014*r),-8*g_+16*ease((u-.36)/.14)),2)); return burbF(im,'eyesF','I have eyes.',(449,1222),(449,880,300),[]) if t>A['eyesF']-.05 else im
    if t<tW: return jkal('not',t,tN,'*',JM.K6,sof(6.4),'Not like THESE!',-1)
    if t<tM1:                                                   # vokas trūkčioja, šypsena laikosi
        u=t-tW; k=int(u*FPS); e='wid' if k<3 else 'kair' if k in(3,4,7,8,9,12,13,14) else 'wid'; return ZC(pard((0,1),tvj('*-'),galva(flo(e,'M'),5+.6*np.sin(k*2.4),3*np.sin(k*2.9)*(k>2)),2),1.75+.09*ease(u/.6))
    if t<tB1: kz,rz=snip_m(t-SN1); return makro2(kz,rz,1.06+.02*(np.exp(-(t-SN1)*14) if t>=SN1 else 0))
    if t<tD: u=t-tB1; y=1130+500*u+900*u*u; return ZW(pard((0,1),TVx(t),galva(judink(flo('pav','M',False),0,0,0,1+.015*osc(u,4,6)),5-10*ease(u/.25)),2,(790+110*u,min(y,1404),70+240*u)))
    if tDr<=t<tA:                                               # suknelė: nuo batelio iki veido, tada visa Sofía
        j=int(round((t-tDr)*FPS)); k=j%36; im=klip((196+(k if k<=18 else 36-k))/24+.002).copy(); u=(t-tDr)*FPS/35
        if t<tDw: z=1.75; c=ease((u-.08)/.8); return kam(im,z,430-20*c,1334-650*c)
        w=(t-tDw)*FPS; return kam(im,1.0+.10*np.exp(-w*.45)+.0012*w,540,900)
    if t<tA: return jkal('dress',t,tD,'*',JM.K6,sof(8.3),'And that dress!')
    if t<tNb:                                                   # prijuostė kaip ant podiumo: suima, pakelia, išskleidžia ir stovi
        u=t-tA; k=0 if u<.13 else 1 if u<.21 else 2; r=bur('apron',t) or 0; q=u-.21; L=flo3(k,'mir' if .13<=u<.21 else None,fm('apron',t) if u>.33 else 'M')
        L=judink(L,-1.5*ease(q/.1),-10*ease(q/.1),0,1-(.03*np.exp(-u*16)) if q<0 else 1+.035*np.exp(-q*10)*np.cos(q*24),piv=(382,1900)); a_=A['apron']+ln('apron')*.45
        im=ZA(pard((0,1),TVx(t),galva(L,(5*ease(q/.1)-9*ease((t-a_)/.12)) if q>0 else 3,0,382),3)); return burbF(im,'apron','I have an apron.',(387,1267),(387,1037,190),[]) if t>A['apron']-.06 else im
    if t<tBe: return jkal('nob',t,tNb,'*',JM.K6,sof(8.3),'Nobody wears...' if t<A['nob']+ln('nob')*.47 else '...it better!',-1)
    if t<tTh:                                                   # „man?“, tada priima komplimentą: širdelė
        u=t-tBe; q=u-.2; L=flo3(0,'wid') if q<0 else flo16(True); L=judink(L,0,0,-(14*np.sin(np.pi*min(1,q/.2)) if q>0 else 0),1+(.045*np.exp(-q*9)*np.cos(q*24) if q>0 else 0),piv=(320,1900)); return ZA(pard((0,1),TVx(t),galva(L,3 if q<0 else -7*ease(q/.12),0,382 if q<0 else 320),3))
    if t<tBl: return jkal('than',t,tTh,'*',JM.K6,sof(8.3),'...than Sofía!')
    if t<tK1:                                                   # 30 kadrų: palaima, viena akis, abi, vyzdžiai, šypsena dingsta, žirklės, antakis, šypsenėlė
        k=int(round((t-tBl)*FPS)); n_=next(j for j,b_ in enumerate((5,9,13,17,21,25,28,99)) if k<b_); e,m=(('lai','M'),('viena','M'),('wid','M'),('tus','M'),('tus','T'),('zem','T'),('ant','T'),('pav','M'))[n_]; u=k/FPS; r=-5*(1-ease((u-.21)/.12))+6*ease((u-.87)/.08)-9*ease((u-1.04)/.08)-3*ease((u-1.17)/.06)
        return ZC(pard((0,1),tvj('*-'),galva(judink(flo(e,m),0,0,0,1-.012*ease((u-.7)/.1)),r),3),1.75+.1*u)
    if t<tS:
        u=t-tP; x=620-95*u; y=1406 if u<.4 else 1406+(u-.4)**2*2600; return ZW(pard((0,1,2,3,4),tvj('*AA' if int(t*6)%2 else '*A',(3*pp(t),8*pp(t),0,1,0)),None,14,(x,y,-260*u,.75)))
    if t<tZ:
        u=t-tS; ri=1500-915*ease((u-.4)/.22)-585*ease((u-1.3)/.3); AKYS_[0]='jay' if u<.95 else 'skard' if u<1.3 else None; m5=jm('five',t) if bur('five',t) else '-'; sn=t-SL; n=5-sum(t>=c for c in CN); sk={j:1+.3*np.exp(-(t-c)*9) for c,j in zip(CN,(4,3,2,1)) if 0<=t-c<.5}; tU=f_(SL-.3)
        if tU<=t<tL:                                            # čik stambiai
            AKYS_[0]=None; hit=np.exp(-sn*13) if sn>=0 else 0
            return cikst('*M' if sn<0 else 'v2_08',0. if sn<-.09 else .5 if sn<0 else 1.,sn<0,(0,3*hit*np.sin(i*2.2),-10*hit),lapelis(sn) if sn>=0 else None)
        if sn<0:
            if A['five']+ln('five')*.55<t: sk={4:1+.12*np.sin(t*20)*np.exp(-(t-A['five']-.7)*3)}
            uz=0. if sn<-.09 else .5; im=stud('*'+m5,uz,True,ri if ri>1 else 0,Pj=(1.6*pp(u,.8),0,8*(bur('five',t) or 0)),kr=None,n=5,sk=sk if u>.5 else {j:.01+.99*ease((u-.06*j)/.18) for j in range(5)})
            return stbur(im,'Five out of five!','five') if A['five']-.08<t else im
        lp=lapelis(sn); kr=lp if lp[1]<2000 else None; q=t-tG
        if t<tG:                                                # laistytuvai gęsta, „Two.“
            tw=t>=A['two']-.06; return du('v2_04+'+jm('two',t) if bur('two',t) else 'v2_04',1.,'jayw' if tw else None if t<CN[0]-.05 else 'skard','M',(-2.4*ease((t-tL)/.12),-20*ease((t-tL)/.12),8*(bur('two',t) or 0)),n,'Two.' if tw else None,'J',kr,sk)
        if t<A['lunch']-.12:                                    # žirklės vėl prasiveria, Jay gūžiasi, dar vienas užgęsta, „One.“
            c=ease((q-.42)/.1); on=t>=A['one']-.06; r=bur('one',t) or 0; im=du('v2_04' if q<.42 else 'v2_08' if not on else 'v2_04+'+jm('one',t) if bur('one',t) else 'v2_04',1. if q<.32 else .5 if q<.4 else 0.,'skard' if t<tO+.1 else 'jayw','M',(-2.4-2.6*c,-20-2*c,46*c-46*ease((t-tO-.04)/.12)+8*r+4*np.sin(i*2.6)*np.exp(-(q-.42)*6)*(c>0)),n,None,None,None,sk)
            return burbF(im,'duone','One.',(int((XX(335)-22-575)*1.2+540),int((YY(1172)-920)*1.2+900)),(int((XX(335)-22-575)*1.2+540),int((YY(1172)-920)*1.2+640),230),[]) if on else im
        r=bur('lunch',t) or 0; h=ease((t-A['lunch'])/.2); return du('v2_04',0. if t<SE-.1 else .5 if t<SE else 1.,'miela',fm('lunch',t),(-5+h,-22+2*h,10*h+12*np.exp(-max(0,t-SE)*12)*(t>=SE)),n,'Lunch is over.' if t>A['lunch']-.06 else None,'F',None,sk,Pf=-6*r)
    u=(t-tZ)/(END-tZ); return makro2(.001-.0*u,(0,0,0),1.,(560+70*np.sin(u*5),-150+2250*u**1.25,40+150*u,2.2))
exec(open(J2+'veidai5.py').read()); exec(open(J2+'f3poza.py').read()); EYE['jayw']=EYE['ant']; EYE['miela']=akys(0,0)
def stbur(im,txt,k):
    key='st'+k
    if key not in _bu: b=JM.sayK(im,txt,K3,k); m=cv2.morphologyEx((cv2.absdiff(im,b).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _bu[key]=(b,m[...,None])
    b,m=_bu[key]; return np.where(m>0,b,im)
if __name__=='__main__':
    import time
    if len(sys.argv)>1:
        T=[.2,.55,tF0+.05,tF0+.3,tF0+.9,tJ+.3,A['today']+.4,A['hit']+.5,A['bug']+.6,bk(2)+.3,A['eyes']+.4,A['not']+.6,A['dress']+.4,A['nob']+.5,A['nob']+1.,A['than']+.5,tS+.7,SL-.35,SL-.2,SL+.02,SL+.2,SL+.5,tL+.1,CN[0]+.05,CN[2]+.05,A['two']+.2,tG+.2,tG+.45,tG+.7,tO+.06,A['one']+.2,A['one']+.5,A['lunch']-.15,A['lunch']+.3,A['lunch']+.8,SE+.1,tZ-.05,tZ+.1,END-.1,END-.01]
        o=[]; t0=time.time()
        for x in T: im=cv2.resize(kadras2(int(x*FPS)),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{x:.2f}',(4,474),0,.6,(0,0,255),2); o.append(im)
        print('s/kadras',(time.time()-t0)/len(T)); cv2.imwrite(O+'w.png',np.vstack([np.hstack(o[k:k+10]) for k in range(0,40,10)]))
    else:
        exec(open(J2+'garsas2.py').read(),dict(globals())); pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',O+'f2.wav','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','176k','-movflags','+faststart',O+'DJ_Jay_2_filmas_1080.mp4'],stdin=subprocess.PIPE)
        for i in range(round(END*FPS)): pr.stdin.write(kadras2(i)[...,::-1].tobytes())
        pr.stdin.close(); pr.wait()
    for r in REP+[x for x in JM.REP if x not in REP]:
        if 'OK' not in r[2]: print('BLOGAI',r)
