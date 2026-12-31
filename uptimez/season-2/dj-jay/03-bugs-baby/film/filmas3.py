"""DJ Jay 3: Dad žiūri. python3 filmas3.py kadrai | visas"""
import keliai3
exec(open(keliai3.O3+'zoom3b.py').read().split("\nF=[(lambda")[0])
FPS=30; f_=lambda t:round(t*FPS)/FPS; _n=np.load(O3+'voices/balsai3.npz'); V={k:_n[k+'#'+str(j)] for k,j in dict(boo=0,today=0,hit=0,five=0,best=0,six=0,one=0,money=0,visit=0).items()}; _n7=np.load(O3+'voices/balsai7.npz'); V.update(dont=_n7['dont#0'],going=_n7['going#3'],one=_n7['one7#0'],aah=_n7['aah#1'])
A={'boo':.72}; t1=2.1; A['today']=t1+.06; tH=f_(A['today']+ln('today')); A['hit']=tH+.03; t5=f_(A['hit']+ln('hit')+.08); A['five']=t5+.12; tC=f_(A['five']+ln('five')+.22); BE=60/94.
tB=f_(tC+6*BE); CB=26*BE; tZm=f_(tB+18.62-CB); tSw=f_(tZm+.5); tPl=f_(tSw+.55); tM=f_(tSw+1.3); A['money']=tM+.22; tV=f_(A['money']+ln('money')+.25); A['visit']=tV+1.6; tN=f_(A['visit']+ln('visit')+.05); tG=f_(tN+.12); tBs=f_(tG+1.); A['best']=tBs+.1; tW=f_(A['best']+ln('best')+.12); tSh=f_(tW+.62); A['six']=tSh+.14; tK=f_(A['six']+ln('six')+.25); A['aah']=tK+.06; tCU=f_(tK+.9); A['dont']=tCU+.06; tCV=f_(A['dont']+ln('dont')+.03); A['going']=tCV+.03; tST=f_(A['going']+ln('going')+.02); A['one']=tST+.22; tO=f_(A['one']+ln('one')+.06); tZ5=f_(tO+.75); tS5=f_(tZ5+1.0); END=f_(tS5+.3)
ENV={k:np.array([np.sqrt((v[int(i*800):int(i*800)+1200]**2).mean()) if i*800<len(v) else 0 for i in range(int(len(v)/800)+2)]) for k,v in V.items()}
print({k:round(v,2) for k,v in dict(A,klipas=tC,b=tB,zoom=tZm,dad=tSw,visit=tV,best=tBs,platus=tW,krato=tK,rekia=tO,END=END).items()})
class Mem(dict):
    def __init__(s,n): s.n=n
    def put(s,k,v):
        if len(s)>=s.n: s.pop(next(iter(s)))
        s[k]=v; return v
_fo=Mem(6); _jj=Mem(14); _kl=Mem(3)
def fonas3(t):
    k=round(t,2); return (_fo[k] if k in _fo else _fo.put(k,fon3(k))).copy()
def jfig(f,rot=0,dx=0,dy=0,sc=1.,tc=1.,px=0,sq=1.):                # Jay studijoje K3 kameroje, juda visas
    im=fonas3(tc); J=_jj[f] if f in _jj else _jj.put(f,jay2(f,XX(335),YY(1172),K3[2],True)[0].clip(0,255).astype(np.uint8)); M=cv2.getRotationMatrix2D((XX(335),1300),-rot,sc); M[1]*=1; M[:,2]+=[dx+px,dy]; J=cv2.warpAffine(J,M,(1080,1920)); J[CUT:]=0
    put(im,J,sh=(17+abs(dx)*.08,17+abs(dy)*.1),op=.22,rim=False,clip=WC); return im
osc=lambda u,d,w:np.exp(-u*d)*np.cos(u*w) if u>=0 else 0
# ---------- Dad iš tavo klipo 57
def k57(i): return cv2.imread(O3+f'out/k57/{i:04d}.png')
_r=rasti(D0,k57(3)[215:425,500:780],np.arange(1.4,1.9,.01)); S57=_r[1]; X57=_r[2]-640*S57; Y57=_r[3]-320*S57; print('klipas57',_r)
_d=Mem(40)
def burna(i,src,at=None):                                         # kita burna iš to paties klipo, pritaikyta pagal akis
    a=k57(i); b=k57(src); e=cv2.cvtColor(a,6)[270:330,560:720]; g=cv2.cvtColor(b,6); _,_,_,p=cv2.minMaxLoc(cv2.matchTemplate(g[230:370,520:760],e,5)); dx,dy=p[0]+520-560,p[1]+230-270; w=cv2.warpAffine(b,np.float32([[1,0,-dx],[0,1,-dy]]),(1280,720)); m=np.zeros(a.shape[:2],np.float32); cv2.ellipse(m,(640+MX,374),(38,23),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),3)[...,None]; return (a*(1-m)+w*m).astype(np.uint8)
MX=0
def dad57(i,src=None):
    k=(i,src)
    if k not in _d:
        im=k57(i) if src is None else burna(i,src); q,a=P_.key(im,S57); _d.put(k,(q,a))
    return _d[k]
_rm=Mem(4)
def kont(tv,key):
    if key not in _rm: _rm.put(key,zr(tele(None,tv),1.12,541,262,250))
    return _rm[key].copy()
def dadF(i,tv,key,src=None,dy=0):
    o=kont(tv,key); q,a=dad57(i,src); y=int(Y57+dy); FF.put(o,q,a,int(X57),y); e=y+q.shape[0]-3; n=1920-e
    if n>0: FF.put(o,np.repeat(q[-6:-5],n,0),np.repeat(a[-6:-5],n,0),int(X57),e)
    return o
TT=lambda im:im[665:1273]
def bubS(im,k,txt,hd,av=()):
    if 'S'+k not in _bu: b=sayS(im,txt,0,hd,av); m=cv2.morphologyEx((cv2.absdiff(im,b).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _bu['S'+k]=(b,m[...,None])
    b,m=_bu['S'+k]; return np.where(m>0,b,im)
HDD=(540,1190,250)
_sb=[JM.gyvas,JM.K6]
KJ.update(today=KZ(1.6),hit=KZ(1.66,462),five=(20,400,1.6),best=KZ(1.85,480)); FJ.clear(); FJ.update(today='#1',best='#v4_16')
_bs={}
def bs(t):
    if t not in _bs: _bs[t]=Image.fromarray(bk3(t)[...,::-1])
    return _bs[t]
def jk3(k,t,a,f0,K,txt,sg=1,tc=.95): return jkal(k,t,a,f0,K,bs(tc),txt,sg)
def nerv(t):                                                       # nervingas: akys laksto, dreba, prakaituoja
    j=int(t*FPS)//2; return TT(priek(jfig('!',.7*np.sin(j*2.1),2.5*np.sin(j*2.9),0)))
def sok(u):                                                        # u nuo išgąsčio: pašoka visas, leidžiasi, pakimba atsilošęs
    h=np.sin(np.pi*min(1,u/.34)) if u<.34 else 0; b=ease(u/.1); j=int(u*FPS)//2; return TT(priek(jfig('v2_08',-11*b,(-34)*b*0+95*b*.9+(3*np.sin(j*2.7) if u>.4 else 0),-105*h-12*b,1-.08*b)))
def lens(R1,u): return z_(R1,1,540,960,540,960)
_g=[None]
def bpat(o,src,X,Y):                                                # burna iš klipo 57 ant kito Dad piešinio, spalva pritaikyta
    q,_=dad57(3,src); mx,my=int((640+MX)*S57),int(374*S57); w,h=64,38; p=q[my-h-8:my+h+8,mx-w-10:mx+w+10].astype(np.float32); y0,x0=Y-h-8,X-w-10; t_=o[y0:y0+p.shape[0],x0:x0+p.shape[1]].astype(np.float32); m=np.zeros(p.shape[:2],np.float32); cv2.ellipse(m,(w+10,h+8),(w-4,h-6),0,0,360,1,-1); rg=(m<.5)&(p.min(2)>120)&(t_.min(2)>120); p+=np.median((t_-p)[rg],0) if rg.any() else 0; m=cv2.GaussianBlur(m,(0,0),4)[...,None]; o[y0:y0+p.shape[0],x0:x0+p.shape[1]]=(t_*(1-m)+p*m).clip(0,255).astype(np.uint8); return o
def bvie(o):                                                       # kur piešinio burna: tamsus brūkšnys po nosimi
    g=o[1300:1395,470:610].min(2); r=(g<75).astype(np.uint8); n,l,st,c=cv2.connectedComponentsWithStats(r); b=[k for k in range(1,n) if st[k,2]>45 and st[k,3]<34]; k=max(b,key=lambda k:st[k,4]); return int(c[k][0]+470),int(c[k][1]+1300)
_bv={}
def pinF(i,tv,key,src=None):
    o=kont(tv,key); d,a=pin(i); FF.put(o,d,a,540-d.shape[1]//2,1920-d.shape[0]); _bv.setdefault(('p',i),bvie(o)); return bpat(o,src,*_bv[('p',i)]) if src else o
_dd=[]
def rodo(u,tv,key,src=None):                                       # didelis pirštas į žiūrovą (biblioteka B 1,0), trumpas smūgis pirmyn
    if not _dd: _dd.append(lib('father_gemini/library_v1/father_library_B_gestures.png',1,0,3.3))
    o=kont(tv,key); d,a=_dd[0]; FF.put(o,d,a,540-d.shape[1]//2,1920-d.shape[0]); _bv.setdefault('r',bvie(o)); o=bpat(o,src,*_bv['r']) if src else o
    z=1+.06*np.exp(-u*9)*np.cos(u*20)
    if abs(z-1)>.002:                                              # smūgis: juda tik Dad, kambarys stovi
        q=kont(tv,key); M=np.float32([[z,0,540*(1-z)],[0,z,1920*(1-z)]]); m=np.zeros((1920,1080),np.float32); FF.put(m3:=np.zeros((1920,1080,3),np.uint8),np.full_like(d,255),a,540-d.shape[1]//2,1920-d.shape[0]); m=cv2.warpAffine(m3,M,(1080,1920)).astype(np.float32)/255; w=cv2.warpAffine(o,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE); o=(q*(1-m)+w*m).clip(0,255).astype(np.uint8)
    return o
def dm(k,t):                                                       # Dad burna: klipo 57 kadrai 49 (dantys), 55 (atvira), 130 (apvali)
    r=bur(k,t); return None if r is None or r<.16 else 49 if r<.45 else 55
def kfr(t): return bk3(t)
def gsk(f,Pj=(0,0,0),t=21.,n=5,six=None,sk=None,gd=(0,0)):
    im=fonas3(t); cl=lambda L:(L.__setitem__(slice(CUT,None),0),L)[1]
    for j,L in enumerate(GS_()): put(im,cl(cv2.warpAffine(L,np.float32([[1,0,0],[0,1,gd[j]]]),(1080,1920))),sh=(17,17),op=.2,rim=False,clip=WC)
    J=_jj[f] if f in _jj else _jj.put(f,jay2(f,XX(335),YY(1172),K3[2],True)[0].clip(0,255).astype(np.uint8)); M=cv2.getRotationMatrix2D((XX(335),1450),-Pj[0],1); M[:,2]+=[Pj[1]+195,Pj[2]]; put(im,cl(cv2.warpAffine(J,M,(1080,1920))),sh=(17,17),op=.2,rim=False,clip=WC); im=JM.panel2(priek(im),n,sk)
    if six: q=im.astype(np.float32); r=G_('can'); put(q,warp(r,190/r.shape[1]*six[2],six[0],six[1],rot=six[3])[0],sh=(8,9),op=.25,rim=False); im=q.clip(0,255).astype(np.uint8)
    return im
_gs=[]
def GS_():
    if not _gs:
        for x,fl in ((168,False),(925,True)):
            d,a=lib('big_men_gemini/library_v1/guard_library_D_basic.png',0,1,3.1); d=np.ascontiguousarray(d[:,::-1] if fl else d); a=np.ascontiguousarray(a[:,::-1] if fl else a); T=np.zeros((1920,1080,3),np.uint8); A_1=T.copy(); y=560; FF.put(T,d,a,x-d.shape[1]//2,y); FF.put(A_1,np.full_like(d,255),a,x-d.shape[1]//2,y); e=y+d.shape[0]-12; T[e:]=T[e-1:e]; A_1[e:]=A_1[e-1:e]; _gs.append(np.dstack([T,A_1[...,0]]))
    return _gs
_kk=Mem(60); _lt=[None]
def krat(i):                                                       # klipo 56b kadras su pamušta akimi (ausinės rodo, kur veidas)
    if i not in _kk:
        g=k56(i); v=np.ascontiguousarray(g[::-1,::-1]); M=None
        try:
            P=_ora2(v); w=P[2,0]-P[0,0]; h=P[1,1]-P[0,1]
            if 120<w<190 and 35<h<75: M=cv2.estimateAffinePartial2D(_ora(N3),P)[0]
        except Exception: pass
        if M is not None:
            hh,ww=v.shape[:2]; w=cv2.warpAffine(N3P,M,(ww,hh),flags=cv2.INTER_AREA); m=cv2.warpAffine(np.maximum(_me,_mp),M,(ww,hh),flags=cv2.INTER_AREA)[...,None]/255.; g=np.ascontiguousarray((v*(1-m)+w*m).astype(np.uint8)[::-1,::-1])
        else: print('be akies',i)
        _kk.put(i,SHK.key(g,1.5))
    return _kk[i]
def k56(i): return cv2.imread(O3+f'out/k56/{i:04d}.png')
J56=[84,88,94,97,99,101,98,94,90,96,99,101,97,92,90,95,99,102,103,104,104,104]; SHK_=J56+[k+52 for k in J56]
def studk(i,n,sk=None,dy=0):
    im=fonas3(21.).clip(0,255).astype(np.uint8); q,a=krat(i); FF.put(im,q,a,int(540-640*1.5),int(1700-q.shape[0]+dy)); return JM.panel2(im,n,sk)
BL=[6,12,18,28,34,40]                                              # smūgiai (klipo kadrais nuo tK)
JU=.92; KQ=1.18; XQ=540; YQ=1500; HDK=(540,1500-int(424*KQ),186); _dk=Mem(40)
def pp(u): k=int(u*24)%22; return 95+(k if k<12 else 22-k)          # akys į viršų, laikosi
def padeda(u):                                                     # padeda ginklą, pakelia ranką, rodo; 118–122 iškirpta (šluostė ten peršoka)
    f=108+u*24*1.4; return min(f if f<118 else f+5,236)
def dadK(fr,tv,src=None):
    i=int(round(max(1,min(240,fr))))
    if i not in _dk:
        q=cv2.imread(O3+f'out/kt/{i:04d}.png'); q[715:]=q[712:713]; q=cv2.resize(q,None,fx=KQ,fy=KQ,interpolation=cv2.INTER_CUBIC); q=cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),2.),-.5,0); f=q.astype(np.float32); g=cv2.GaussianBlur(f[...,1]-np.maximum(f[...,0],f[...,2]),(0,0),1); al=1-np.clip((g-14)/30,0,1); w=(al<1)|(cv2.erode(al,np.ones((5,5)))<1); f[...,1]=np.where(w,np.minimum(f[...,1],np.maximum(f[...,0],f[...,2])),f[...,1]); _dk.put(i,(f.clip(0,255).astype(np.uint8),al))
    q,al=_dk[i]; o=zr(tele(None,tv),1.12,541,262,250); y=YQ-int(617*KQ); x=XQ-int(637*KQ); FF.put(o,q,al,x,y); e=y+q.shape[0]-6; o[e:]=np.median(o[e-4:e,20:200],(0,1)); return bpat(o,src,x+int(639.5*KQ),y+int(289.5*KQ)) if src else o
def dm3(k,t):
    s=dm(k,t); return 130 if s==55 and k=='boo' else s
def sokD(u):                                                       # didelis šuolis: beveik iš ekrano, nusileidžia atsilošęs
    h=np.sin(np.pi*min(1,u/.4)) if u<.4 else 0; b=ease(u/.08); j=int(u*FPS)//2; return TT(priek(jfig('v2_08',-13*b,85*b+(3*np.sin(j*2.7) if u>.45 else 0),-250*h-12*b,1-.06*b)))
_tk=[None]
def tikrK(u,im):
    if _tk[0] is None: r=rasti(dadK(64,klt(18.62))[700:1400],TP,np.arange(.6,1.4,.01)); _tk[0]=(r[1],r[2],r[3]+700); print('dad4',r)
    k,cx2,cy2=_tk[0]; z=(ZT/k)**u; w=(z-1)/(ZT/k-1); return im if u<=0 else z_(im,z,cx2,cy2,cx2+(540-cx2)*w,cy2+(900-cy2)*w)
def kadras3(i):
    t=i/FPS+1e-6; _kv=lambda x:kfr(x)
    if t<t1:                                                       # Dad iš priekio valo ginklą, akys į viršų, „Boo.“, tame pačiame kadre Jay pašoka
        fr=64+24*t if t<.46 else 91+30*(t-.46) if t<.6 else pp(t-.6) if t<t1-.3 else 108+20*(t-t1+.3)
        tv=nerv(t) if t<JU else sokD(t-JU); im=dadK(fr,tv,dm3('boo',t)); return bubS(im,'boo','Boo.',HDK) if t>A['boo']-.04 else im
    if t<tH: return jk3('today',t,t1,'*',JM.K6,'Today we are watching...')
    if t<t5: return jk3('hit',t,tH,'*',JM.K6,"Don's new hit!",-1)
    if t<tC:
        u=t-t5; return JM.panel2(jk3('five',t,t5,'*',(20,400,1.6),'Five out of five!'),5,{j:.01+.99*ease((u-.05*j)/.16)+.22*osc(u-.05*j-.16,9,24) for j in range(5)})
    if t<tB: return titras(kfr(t-tC),t-tC)
    if t<tZm: return kfr(CB+t-tB)
    if t<tSw: return reel(ease((t-tZm)/(tSw-tZm-1/FPS)))
    if t<tM:
        u=t-tSw; return tikrK(1-ease((u-.1)/.45),dadK(94-(tM-t)*24,klt(min(19.75,18.62+max(0,u-.12)))))
    if t<tV:
        im=dadK(pp(t-tM),klt(19.75),dm3('money',t)); return bubS(im,'money','My money.',HDK) if t>A['money']-.05 else im
    if tG<=t<tBs: return sarg(t-tG)
    if t<tBs:
        im=dadK(padeda(t-tV),klt(19.75),dm3('visit',t)); return bubS(im,'visit','Visit him.',HDK) if t>A['visit']-.05 else im
    if t<tW: return jk3('best',t,tBs,'#v4_16',JM.K6,'Best song EVER!',1,21.)
    if t<tSh: u=t-tW; return gsk('#v4_16:M' if u<.22 else 'v2_04' ,(1.2*osc(u,6,12)*0+(-3*ease((u-.22)/.1)),-8*ease((u-.22)/.1),0))
    if t<tK:
        u=t-tSh; r=bur('six',t) or 0; q=ease((u-.2)/.3); six=(1500-565*q,300+220*q,1+.3*osc(u-.5,8,20),-16+200*(1-q)) if u>.2 else None; w=int(u*FPS)//2; im=gsk('v2_08' if not bur('six',t) else 'v2_04+'+jm('six',t),(-4+4*osc(u,7,22)+.8*np.sin(w*2.6),-14,-46*np.exp(-u*9)*np.cos(u*20)-6*r),six=six); return burbF(im,'six3','Six out of five?!',(XX(335)+181,YY(1172)),(XX(335)+181,YY(1172)-260,230),[]) if t>A['six']-.05 else im
    if t<tCU:
        k=min(int((t-tK)*24*1.0),21); n=5-sum(k>=b for b in (6,18)); hb=[k-b for b in (6,12,18) if 0<=k-b<4]; return studk(SHK_[k],n,None,10*np.exp(-hb[0]) if hb else 0)
    if t<tO: return stamb(t)
    if t<tZ5: return galas(t)
    fr=64-24*(END-t); u=ease((t-tZ5)/.62)                            # kamera atsitraukia: studija dingsta Dad telike, jis valo ginklą be pertrūkio iki 0:00
    if t>=tS5+.13: return dadK(fr,nerv(max(0,.2-(END-t))))
    if t>=tS5: return dadK(fr,snieg(int(t*FPS)))
    G=galas(t); 
    if u>=1: return dadK(fr,G[CY5:CY5+608])
    z=(1920/490)**(1-u); cx,cy=540,495+(960-495)*(1-u); o=dadK(fr,G[CY5:CY5+608]); o=cv2.warpAffine(o,np.float32([[z,0,cx-540*z],[0,z,cy-495*z]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    w,h=871*z,490*z; sc=min(1,w/1080); v=np.clip((1920/h-1)/(1920/490-1),0,1); fy=960+(CY5+304-960)*v; M=np.float32([[sc,0,cx-540*sc],[0,sc,cy-fy*sc]]); g=cv2.warpAffine(G,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    a,b,c,d=[int(round(q)) for q in (max(0,cy-h/2),min(1920,cy+h/2),max(0,cx-w/2),min(1080,cx+w/2))]; o[a:b,c:d]=g[a:b,c:d]; return o
CY5=1010
def depthN(u): return 0. if u<0 or u>.62 else ease(u/.13) if u<.26 else 1-ease((u-.26)/.36)
def nod(d, a, cx, n):                                                                                             # the series' nod (uptimez/src/rig_nod.py, "standard": the head drops at the neck, the face slides inside it) on the painted guard
    if n <= 0: return d, a
    H_, W_ = a.shape; top, neck, hh = 250, 577, 320; u = hh / (117 * 1.2); dr, fc = 6 * u * n, 9 * u * n; Y, X = np.mgrid[0:H_, 0:W_].astype(np.float32); y = (Y - dr - (top + 185)) / 150; x = (X - cx) / 135
    q = np.clip((1 - np.sqrt(x * x + y * y)) / .3, 0, 1); bump = q * q * (3 - 2 * q); my = np.where((Y < neck + dr) & (np.abs(X - cx) < 172), Y - dr - fc * bump, Y); return cv2.remap(d, X, my, cv2.INTER_CUBIC), cv2.remap(a, X, my, cv2.INTER_LINEAR)
def depth(t):
    e = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u))); return 0 if t <= 0 else e(t / .14) if t < .14 else 1 if t < .24 else 1 - e((t - .24) / .24)
_sg=[]; _gn=[]
def ginkl():                                                       # Dad ginklas ant stalo prieš apsauginius (iškirptas iš klipo 200 kadro)
    if not _gn:
        P=[(48,240),(70,210),(250,128),(395,82),(425,76),(450,84),(478,78),(513,70),(520,58),(512,46),(497,38),(508,29),(530,35),(545,60),(570,64),(612,45),(700,70),(835,115),(862,128),(890,124),(960,126),(990,138),(1002,168),(1040,182),(1200,229),(1312,262),(1345,254),(1373,260),(1373,284),(1390,305),(1380,337),(1350,356),(1328,346),(1160,302),(1140,314),(1118,307),(945,258),(925,287),(830,378),(800,390),(560,372),(338,352),(326,335),(342,318),(318,298),(325,283),(400,225),(426,212),(345,234),(300,277),(262,337),(232,354),(150,337),(75,302),(52,267)]
        i=cv2.imread(O3+'out/kg/0200.png')[575:712,390:920]; k=5.4; I=cv2.resize(i,None,fx=k/3,fy=k/3,interpolation=cv2.INTER_CUBIC); I=cv2.addWeighted(I,1.6,cv2.GaussianBlur(I,(0,0),2.4),-.6,0); m=np.zeros(I.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(x*k/9*16,y*k/9*16) for x,y in P])],255,shift=4,lineType=cv2.LINE_AA); _gn.append((I,cv2.GaussianBlur(np.float32(m)/255,(0,0),.7)))
    return _gn[0]
def sarg(u):                                                       # du apsauginiai linkteli (Good Investment, wom_puppets_draft_v1.guards)
    if not _sg:
        b=zr(ROOM.copy(),1.12,541,262,250)[785:1400]; b=cv2.GaussianBlur(cv2.resize(b,(1080,1920),interpolation=cv2.INTER_CUBIC),(0,0),3); d,a=FF.cut(FF.cell(PH+'big_men_gemini/library_v1/guard_library_D_basic.png',0,1,m=4),3.4,pockets=True); d=d.copy(); a=np.float32(a); a=a/255 if a.max()>1.5 else a; c_=d.shape[1]//2+70; h_=np.zeros(a.shape,np.float32); cv2.fillPoly(h_,[np.int32([(x+c_,y+380) for x,y in ((64,117),(58,134),(51,149),(43,166),(54,169),(66,174),(67,158),(64,146),(66,130))])],1.); a=a*(1-cv2.GaussianBlur(h_,(0,0),.9)); a=np.minimum(a,cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.8)); _sg.append((b,d,a,d.shape[1]//2+7))
    b,d,a,cx=_sg[0]; b=b.copy()
    for x,fl,t0 in ((-235,1,.16),(275,0,.16+5/24)):
        i,m=nod(d,a,cx,depthN(u-t0)); i,m=(np.ascontiguousarray(i[:,::-1]),np.ascontiguousarray(m[:,::-1])) if fl else (i,m); FF.put(b,i,m,x,440)
    q=cv2.resize(cv2.imread(O3+'out/kt/0001.png')[616:712,60:62],(1080,int(96*KQ)),interpolation=cv2.INTER_CUBIC); y=1440; b[y:y+len(q)]=q; b[y+len(q):]=q[-1:]; g_,m_=ginkl(); FF.put(b,g_,m_,540-g_.shape[1]//2,1452); return b
def snieg(i):
    r=np.random.default_rng(i); n=cv2.resize(r.integers(20,235,(76,135),np.uint8),(1080,608),interpolation=cv2.INTER_NEAREST); n[(np.arange(608)//6+i)%3==0]//=2; return cv2.merge([n,n,n])
def galas(t):
    u=t-tO; n=3 if u<.1 else 2 if u<.28 else 1; h=[u-b for b in (.1,.28) if 0<=u-b<.18]; k=int(max(0,u-.3)*12); return studk(153 if u<.14 else 154 if u<.24 else 155,n,{0:1+.5*np.exp(-(u-.28)*7)} if u>=.28 else None,14*np.exp(-h[-1]*18) if h else 0)
_cb=[]; _fj=Mem(16)
_ti=[]
def titras(im,u):                                                  # klipo titras kaip muzikos kanale: apačioje kairėje, įvažiuoja ant dūžio
    a=min(ease((u-.3)/.2),1-ease((u-3.45)/.16)) if .3<u<3.61 else 0
    if a<=0: return im
    if not _ti:
        p=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=_ID.Draw(p); x=84; y=1196; INK_=(22,12,30,255)
        for tx,sz,col,dy in (('DON',62,(255,255,255,255),70),('“Bugs, Baby”',80,(255,214,64,255),92),('UptimeZ Inc.',46,(255,255,255,255),0)): f=_IF.truetype(LIL,sz); d.text((x+5,y+6),tx,font=f,fill=INK_,stroke_width=7,stroke_fill=INK_); d.text((x,y),tx,font=f,fill=col,stroke_width=5,stroke_fill=INK_); y+=dy
        d.rectangle((46,1200,60,1406),fill=(255,214,64,255),outline=INK_,width=4); q=np.array(p); _ti.append((q[...,:3][...,::-1].astype(np.float32),q[...,3:].astype(np.float32)/255))
    c,m=_ti[0]; dx=int(-760*(1-a)); M=np.float32([[1,0,dx],[0,1,0]]); m=cv2.warpAffine(m,M,(1080,1920))[...,None]; c=cv2.warpAffine(c,M,(1080,1920)); return (im*(1-m)+c*m).clip(0,255).astype(np.uint8)
def cuf():                                                         # fonas stambiam: studija ir apsauginių kostiumai kraštuose
    if not _cb:
        a=studk(155,3); c=JM.panel2(fonas3(21.).clip(0,255).astype(np.uint8),3); c[:, :285]=a[:, :285]; c[:,815:]=a[:,815:]; z=1.7; c=cv2.warpAffine(c,np.float32([[z,0,540-540*z],[0,z,960-1330*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); _cb.append(cv2.GaussianBlur(c,(0,0),3))
    return _cb[0].copy()
def svar(J,f):                                                     # stambiam kadrui: mėlynės, pleistro, nosies ir burnos kraštai
    c=J[...,:3].copy(); a=J[...,3].copy(); O_=np.median(c[590:640,620:680].reshape(-1,3),0); INK_=(30,26,40); S=8
    def dr(fn): k=np.zeros(a.shape,np.uint8); fn(k); return cv2.GaussianBlur(k,(0,0),.8).astype(np.float32)[...,None]/255
    def pild(m,col):
        nonlocal c
        c=(c*(1-m)+np.float32(col)*m).astype(np.uint8)
    ln_=lambda P,w:dr(lambda k:cv2.polylines(k,[np.int32([(x*S,y*S) for x,y in P])],False,255,w,cv2.LINE_AA,3))
    def zied(k): cv2.ellipse(k,(646,503),(92,98),0,0,360,255,-1); cv2.ellipse(k,(646,504),(66,76),0,0,360,0,-1); k[:424]=0; k[:, :561]=0; k[:,722:]=0
    pild(dr(zied),O_)
    def ples(k): k[552:664,378:500]=255*((a[552:664,378:500]<200)|(c[552:664,378:500].max(2)<16)); k[:]=cv2.dilate(k,np.ones((3,3),np.uint8))
    pild(dr(ples),O_); a[552:664,378:500]=255; a[424:612,552:722]=255; pild(dr(lambda k:cv2.fillPoly(k,[np.int32([(578,560),(592,560),(592,592),(584,592)])],255)),O_); pild(ln_([(559,532),(583,607)],4),INK_)
    if f.endswith('+O'): pild(dr(lambda k:cv2.fillPoly(k,[np.int32([(497,676),(507,669),(540,665),(573,669),(583,676)])],255)),(38,34,104)); pild(ln_([(494,682),(499,674),(509,668),(524,665),(540,664),(556,665),(571,668),(581,674),(586,682)],5),INK_)
    return np.dstack([c,a])
def cuj(f):
    if f not in _fj: 
        J=jay2(f,540,800,1.6,True)[0].clip(0,255).astype(np.uint8).copy(); B=J[...,:3].astype(int); Y_,X_=np.mgrid[:1920,:1080]
        sk_=(B[...,2]>150)&(B[...,2]-B[...,0]>50)&(Y_>1130)&(abs(X_-540)>120); sk_=cv2.dilate(sk_.astype(np.uint8),np.ones((21,21),np.uint8))>0; sk_&=(Y_>1130)&(abs(X_-540)>205); J[sk_]=0      # plaštakos: aukštyn kojom jos kabotų ne į tą pusę
        _fj.put(f,svar(J,f))
    return _fj[f]
def lasai(im,u,am):                                                # prakaito lašai lekia nuo kratymo
    if am<=0: return im
    for j in range(6):
        p=(u*2.2+j*.37)%1; sd=-1 if j%2 else 1; x=540+sd*(375+110*p+12*j); y=800+(j*61)%240-170*p+430*p*p; r=(30+5*(j%3))*(1-.5*p)*am
        for q,c in ((r+5,(30,22,28)),(r,(240,205,140))): cv2.ellipse(im,(int(x),int(y)),(int(q*.72),int(q)),sd*25,0,360,c,-1,cv2.LINE_AA)
    return im
LIL='/root/.fonts/LilitaOne-Regular.ttf'
from PIL import ImageDraw as _ID,ImageFont as _IF
def dez(im,txt,cx,cy,tip,sz):                                      # burbulas virš smakro, uodegėlė žemyn
    p=Image.fromarray(im[...,::-1].copy()); f=_IF.truetype(LIL,sz); d=_ID.Draw(p); b=d.multiline_textbbox((0,0),txt,font=f,align='center',spacing=4); w,h=b[2]-b[0],b[3]-b[1]; x0,y0,x1,y1=cx-w/2-30,cy-h/2-22,cx+w/2+30,cy+h/2+22; K_=(24,16,18)
    d.polygon([(cx-28,y1-4),(cx+28,y1-4),tip],fill='white',outline=K_,width=6); d.rectangle((x0,y0,x1,y1),fill='white',outline=K_,width=6); d.polygon([(cx-21,y1-7),(cx+21,y1-7),(tip[0],tip[1]-15)],fill='white'); d.multiline_text((cx-w/2-b[0],cy-h/2-b[1]),txt,font=f,fill=K_,align='center',spacing=4); return np.array(p)[...,::-1].copy()
def stamb(t):                                                      # stambiai, aukštyn kojom: panika, lūpos pagal balsą
    im=cuf(); k='dont' if t<tCV else 'going' if t<tST else 'one'; sh=1. if t<tST-.05 else max(0.,1-(t-tST+.05)/.12); u=t-tCU; w=int(u*FPS)//2/15.
    r=bur(k,t); m='M' if r is None or r<.1 else 'mazas' if r<.26 else 'E' if r<.45 else 'O' if (r<.72 or k!='one' and int(t*5)%2) else 'AA'
    f='v2_08+'+m if m!='M' else 'v2_08'
    ph_=2*np.pi*3.1*w; dy=sh*52*np.sin(ph_); dx=sh*26*np.sin(ph_*.5+.6); ro=180+sh*9*np.sin(ph_*.5)+(1-sh)*(3+1.0*np.sin(int(u*FPS)//3*2.1)); sc=(1. if k=='dont' else 1.13 if k=='going' else 1.04)*(1+.045*(r or 0)); sy=1+sh*.05*np.cos(ph_)
    J=cuj(f); c=(540,470); sc*=1.075; M=cv2.getRotationMatrix2D(c,ro,sc); M[1]*=sy; M[:,2]+=[dx,dy+360-(sy-1)*470]; J=cv2.warpAffine(J,M,(1080,1920),flags=cv2.INTER_LINEAR); q=im.astype(np.float32); put(q,J,sh=(20,24),op=.25,rim=False); im=lasai(q.clip(0,255).astype(np.uint8),u,sh)
    if t>A[k]-.04: im=dez(im,{'dont':"I DON'T UNDERSTAND!",'going':"WHAT'S GOING ON?!",'one':"One! One out of five!"}[k],540,215,(550,385),76 if k!='one' else 62)
    return im
def bub1(im):
    if 'S1' not in _bu: b=burb1(im); m=cv2.morphologyEx((cv2.absdiff(im,b).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _bu['S1']=(b,m[...,None])
    b,m=_bu['S1']; return np.where(m>0,b,im)
def burb1(im): return sayS(im,'One! One out of five!',0,(540,1480,130))
def base2(tc,u): im=kont(klt(tc),('b',round(tc,2))); d,a=A10b(); FF.put(im,d,a,540-d.shape[1]//2,1920-d.shape[0]); return im
_a10=[]
def A10b():
    if not _a10: _a10.append(A10())
    return _a10[0]
if __name__=='__main__' or True:
    Z_=2 if len(ARG3)>1 else 1
    if ARG3 and ARG3[0]=='kadrai':
        import time; T=[float(x) for x in ARG3[1:]] or [.1,.5,.62,.75,1.0,1.3,1.6,1.8,2.4,t1+.3,t1+.8,tH+.5,t5+.12,t5+.5,t5+1,tC+1,tC+3,tB+.6,tB+1.5,tZm+.25,tSw-.02,tSw+.02,tSw+.35,tSw+.9,tM-.1,tM+.1,tM+.5,tM+.9,tV+.1,tV+.4,tV+.9,tV+1.3,tN+.3,tBs+.4,tBs+.9,tW+.1,tW+.45,tSh+.08,tSh+.4,tSh+.9,tK+.1,tK+.4,tK+.8,tK+1.3,tK+1.9,tO+.1,tO+.4,tO+.9,END-.05]
        t0=time.time(); o=[]
        for x in T: im=cv2.resize(kadras3(int(x*FPS+.01)),(270*Z_,480*Z_),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{x:.2f}',(4,474),0,.6,(0,0,255),2); o.append(im)
        while len(o)%10: o.append(o[0]*0)
        print('s/kadras',(time.time()-t0)/len(T)); cv2.imwrite(O3+'out/w.png',np.vstack([np.hstack(o[k:k+10]) for k in range(0,len(o),10)]))
    if ARG3 and ARG3[0]=='garsas': exec(open(O3+'garsas3.py').read())
    if ARG3 and ARG3[0]=='dalis':                                   # dalis a b failas
        a,b=int(ARG3[1]),int(ARG3[2]); N_=round(END*FPS); b=min(b,N_); pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',ARG3[3]],stdin=subprocess.PIPE)
        for i in range(a,b): pr.stdin.write(np.ascontiguousarray(kadras3(i)[...,::-1]).tobytes())
        pr.stdin.close(); pr.wait()
