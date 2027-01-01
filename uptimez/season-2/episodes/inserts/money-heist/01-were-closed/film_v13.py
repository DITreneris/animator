"""We're Closed, whole film with the acted opening (31 Dec 18:29). bash fetch.sh; python3 film_v4.py OUT.mp4 [stills: comma list of frames]"""
import sys,subprocess,math,cv2,numpy as np,soundfile as sf,scipy.signal as sg
import run_film_v3 as R, scene_v2 as X, club_v3 as V, club_v1 as K, neon_v1 as NV, props_in as P, guests as G, board_v5 as Y, board_v3 as B3, board_v4 as Q, neon_uptimez as NU, we_closed_stills_v1 as A
from board_v3 import bub,face,pose,sweat,zoom as zm,club,night,wall
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
import os
OW=int(os.environ.get('OW','540')); CRF=os.environ.get('CRF','17')
FPS=30; S=48000; ease=lambda u:(lambda u:u*u*(3-2*u))(min(max(u,0),1)); eo=lambda u:1-(1-min(max(u,0),1))**3
def rd(n): a,s=sf.read(OUT+"voices/"+n); a=a if a.ndim==1 else a.mean(1); a=sg.resample_poly(a,S,s) if s!=S else a; return a/np.abs(a).max()
VO={k:rd(v+".wav") for k,v in dict(perf="A1_perfetto",ciao="A2_ciao",open="A3_are_you_open",now="A4_and_now",fav="A5_per_favore",perf2="A7_perfetto_2",no="dad_no").items()}
def lev(k,t):
    """how open the mouth is t seconds into line k"""
    a=VO[k]; i=int(t*S)
    if t<0 or i>=len(a): return 0.
    r=np.sqrt((a[max(0,i-700):i+1200]**2).mean()); return float(np.clip((r-.03)/.26,0,.72))
def pm(a):
    al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32)
def place(im,q,s,x,y,rot=0.,piv=(0,0),sx=1.,sy=1.):
    """premultiplied layer q: its (0,0) lands on x,y at scale s; turned and squashed about piv (its own px)"""
    c,n=math.cos(math.radians(rot)),math.sin(math.radians(rot)); M=np.array([[c*sx,-n*sy],[n*sx,c*sy]])*s; p=np.array(piv,float); t=np.array([x,y])+p*s-M@p; r=cv2.warpAffine(q,np.float32([[M[0,0],M[0,1],t[0]],[M[1,0],M[1,1],t[1]]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR); return im*(1-r[...,3:])+r[...,:3]
def cam(im,z,cx=540,cy=960,dx=0,dy=0): return cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,cx*(1-z)+dx],[0,z,cy*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
SMILE1=((449,551),(470,558),(500,557),(550,547),(600,520),(632,493),(648,474),(666,482),(650,466),(622,465))
def mouth(a,x,y,w,o,rot=0,er=(1.25,.2),teeth=True):
    """a talking mouth over the drawn one; a: BGRA drawing"""
    if o<.06: return a
    a=a.copy(); b=a[...,:3].astype(np.uint8).copy()
    if er is SMILE1: cv2.polylines(b,[np.int32(SMILE1)],False,b[610,540].tolist(),20,cv2.LINE_AA); er=(.62,.12)
    sk=np.median(b[int(y+w*.36):int(y+w*.44),int(x-w*.12):int(x+w*.12)].reshape(-1,3),0).tolist(); h=w*(.10+.26*o); ww=w*(.40-.07*o); k=8
    E=lambda rx,ry,c,th=-1,dy=0:cv2.ellipse(b,(int(x*k),int((y+dy)*k)),(int(rx*k),int(ry*k)),rot,0,360,c,th,cv2.LINE_AA,3)
    E(w*.5*er[0],w*er[1],sk); E(ww,h,(30,18,60)); m=np.zeros(b.shape[:2],np.uint8); cv2.ellipse(m,(int(x*k),int(y*k)),(int(ww*k),int(h*k)),rot,0,360,255,-1,cv2.LINE_AA,3)
    if teeth and o>.25: t=b.copy(); cv2.ellipse(t,(int(x*k),int((y-h*1.05)*k)),(int(ww*k),int(h*.62*k)),rot,0,360,(240,244,250),-1,cv2.LINE_AA,3); cv2.ellipse(t,(int(x*k),int((y+h*.95)*k)),(int(ww*.7*k),int(h*.55*k)),rot,0,360,(92,92,226),-1,cv2.LINE_AA,3); f=m[...,None]/255.; b=(b*(1-f)+t*f).astype(np.uint8)
    cv2.ellipse(b,(int(x*k),int(y*k)),(int(ww*k),int(h*k)),rot,0,360,(24,20,34),max(3,int(w*.045)),cv2.LINE_AA,3); a[...,:3]=b; return a
DA=Y.dad("dad_A"); FC={i:face(i) for i in (0,1,3)}; MP={0:(577,522,190,0),1:(545,580,150,-13)}
def dadA(o=0,blink=False):
    a=mouth(DA,1292,642,150,o*.8,0,(1.0,.10),False) if o>.06 else DA
    if blink:
        a=a.copy(); b=a[...,:3].astype(np.uint8).copy(); sk=b[570,1330].tolist()
        for x in (1197,1388): cv2.ellipse(b,(x,503),(60,38),0,0,360,sk,-1,cv2.LINE_AA); cv2.line(b,(x-58,512),(x+58,512),(24,20,34),11,cv2.LINE_AA)
        a[...,:3]=b
    return pm(a)
D_={}
def dq(o,bl):
    k=(round(o*5)/5,bl)
    if k not in D_: D_[k]=dadA(*k)
    return D_[k]
F_={}
def fq(i,o=0):
    k=(i,round(o*6)/6)
    if k not in F_: x=FC[i]; F_[k]=pm(mouth(x,MP[i][0],MP[i][1],MP[i][2],k[1],MP[i][3],SMILE1 if i==1 else (1.25,.2)) if i in MP else x)
    return F_[k]
def head(im,i,o,t,s=1.06,x=-88,y=809,lean=0): return place(im,fq(i,o),s,x,y-10*o,lean+1.2*math.sin(t*3.1)+2.2*o,(590,1048),1.,1+.006*math.sin(t*4.4)+.02*o)
# ---- 1 the pick
BG1=night(zm(club(),1.75,430,860),.8); P01=pm(pose("01_Visraktis"))
def s1(t):
    o=lev("perf",t-.12); im=place(BG1,P01,3.05,-560,560,-1.1*math.sin(t*3)+2.4*o,(330,440),1.,1+.008*math.sin(t*5)+.012*o)
    g=max(0,1-abs(t-.18)/.14)
    if g>0: c0=surf(); s,c=c0; c.translate(272,1062); [ (c.move_to if i==0 else c.line_to)((74 if i%2==0 else 13)*g*math.cos(i*math.pi/4+t*2),(74 if i%2==0 else 13)*g*math.sin(i*math.pi/4+t*2)) for i in range(8) ]; c.close_path(); c.set_source_rgb(1,1,.92); c.fill(); im=over(im,s)
    if .10<t<1.15: im=bub(im,"Perfetto.",(345,250),(312,392))
    return cam(im,1+.05*ease(t/1.25),500,1000)
# ---- 2, 4 the door
PF=X.Pf; LF=A.door(); CG=X.g(PF,"bar_1",0,540,1.,640,60,.20,True); _s,_c=surf(); P.prop(_c,"11_Cigar",862,1000,-90,.15); CG=over(CG,_s)
def door(t,o=0,gap=1.,blink=False,line=None,z=1.):
    e=.45+.30*math.sin(t*2.3)+.25*max(0,math.sin(t*1.1+1)); im=K.glow(CG,905,994,34+14*e,(1,.45,.1),.45+.4*e); im=place(im,dq(o,blink),.98,540-1288*.98,455-140*.98+2.5*math.sin(t*2.1),0,(1288,1400),1,1+.004*math.sin(t*2.1)); im=V.front(im,PF,1383,1409); im=cam(im,z,540,900); w=int(540-470*gap)
    im[:,:w]=cv2.resize(LF[:,:540],(w,H),interpolation=cv2.INTER_AREA)*(1-.5*gap); im[:,W-w:]=cv2.resize(LF[:,540:],(w,H),interpolation=cv2.INTER_AREA)*(1-.5*gap); return bub(im,line,(56,200),(168,315)) if line else im
def s2(t): return door(t,0,eo((t-.05)/.30),.62<t<.74,z=1+.06*eo(t/.9))
def s4(t): o=lev("no",t-.10); return door(t+1.85,o,1.,False,"No." if t>.08 else None,1.06+.02*ease(t/.95))
# ---- 3 the question
BG3=night(zm(club(),2.1,540,700),.75)
def s3(t):
    o=max(lev("ciao",t-.05),lev("open",t-.78)); im=head(BG3,0,o,t); im=sweat(im,800,930+130*ease((t-.7)/1.1),1.3) if t>.5 else im
    return cam(bub(im,"Ciao! Are you open?",(60,290),(222,424)) if t>.04 else im,1+.03*ease(t/1.85),540,1150)
# ---- 5 the window; 6 inside it
WIN=[]
def inside(t,o=0,z=1.):
    if not WIN: b=V.shade(NV.neon(28),540,700,560,900,.34); WIN.append(b); a=G.cut("bar_1"); WIN.append(pm(np.dstack([a[:,0:540,:3]*.55,a[:,0:540,3]]))); WIN.append(pm(np.dstack([a[:,560:1010,:3]*.55,a[:,560:1010,3]])))
    im=place(WIN[0],WIN[1],1.25,-120,-330+5*math.sin(t*2.6),.7*math.sin(t*1.7),(270,1500)); im=place(im,WIN[2],1.25,600,-420+5*math.sin(t*2.2+1),-.7*math.sin(t*1.9),(225,1500)); return place(im,dq(o,False),1.05,540-1288*1.05,500-140*1.05+2.5*math.sin(t*2.2),0,(1288,1400))
FR,_c=surf()
for q in ((0,0,W,44),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): _c.rectangle(*q); fs(_c,(.17,.15,.18),11)
h0=B3.hole; hw,hh=h0[2]-h0[0],h0[3]-h0[1]; W5=wall(); _s,_c=surf(); _c.rectangle(-20,1730,W+40,300); fs(_c,(.22,.24,.36),9); _c.set_source_rgb(.10,.10,.16); _c.set_line_width(6)
for a,b in ((180,60),(470,400),(770,760),(1040,1110)): _c.move_to(a,1734); _c.line_to(b,1920); _c.stroke()
for y in (70,128): A.rr(_c,-30,y,W+60,20,10); _c.set_source_rgb(.90,.20,.30); _c.fill()
W5=over(W5,_s); _p=pose("10_Pakelia_langa").copy(); _b,_g,_r=_p[...,0],_p[...,1],_p[...,2]; _yy=np.arange(704)[:,None]; _w=(_b<78)&(_r>70)&(_r-_b>45)&(np.arange(704)[None]>(288+40*((_yy>225)&(_yy<283)))); _Y=(.11*_b+.59*_g+.3*_r)[...,None]; _p[...,:3]=np.where(_w[...,None],np.clip(_Y*np.array([.42,.36,.36])+8,0,255),_p[...,:3]); P10=pm(_p); SM=[]
def s5(t):
    if not SM: SM.append(cv2.resize(np.clip(inside(0)[360:360+int(W*hh/hw)],0,255),(hw,hh),interpolation=cv2.INTER_AREA))
    u=eo((t-.06)/.34); im=W5.copy(); im[h0[1]:h0[3],h0[0]:h0[2]]=SM[0]; y=int(hh*(1-u))
    if y>2: g=np.zeros((hh,hw,3),np.float32)+np.float32((60,34,30)); g[:,::]+=0; im[h0[1]:h0[1]+y,h0[0]:h0[2]]=g[:y]
    o=lev("now",t-.22); im=place(im,P10,2.25,-215,330+16*(1-u)-6*o,1.*o,(150,690)); return cam(bub(im,"And now?",(150,150),(150,262)) if t>.18 else im,1+.04*ease(t/1.15),620,900)
def s6(t): o=lev("no",t-.10); im=over(inside(t+.4,o),FR); im=cam(im,1+.05*ease(t/1.),540,900); return bub(im,"No.",(56,120),(172,335)) if t>.08 else im
# ---- 7, 9-11 Tomas's take
TK=[]
def take(i):
    if not TK:
        c=cv2.VideoCapture(OUT+"klipai/v11_dad_casino.mp4")
        while 1:
            ok,a=c.read()
            if not ok: break
            TK.append(a)
    return TK[int(min(max(i,0),62))].astype(np.float32)
def s7(t): return cam(take(8*ease(t/.7)*.95),1.10-.10*eo(t/.55),540,800)
BG8=cv2.GaussianBlur(V.shade(V.plate("4_suvis"),540,700,700,900,.42),(0,0),9)
def s8(t):
    sw=8*math.sin(t*3.4); im=BG8; s,c=surf(); c.set_line_width(1); c.save(); c.translate(842,-20); c.rotate(-math.radians(sw*.25)); c.rectangle(-22,0,44,H+80); fs(c,(.85,.64,.34),9); c.set_source_rgb(.55,.36,.16); c.set_line_width(6)
    for y in range(-20,H+60,52): c.move_to(-18,y+34); c.line_to(18,y); c.stroke()
    c.restore(); im=over(im,s); o=lev("fav",t-.10); j=np.random.default_rng(int(t*15)).normal(size=2)*2.2; im=place(im,fq(3),1.06,-120+sw+j[0],809+j[1]-9*o,.9*math.sin(t*3.4),(590,1048),1.,1+.02*o); im=sweat(sweat(sweat(im,820+sw,930+110*ease(t/1.2),1.3),160+sw,1080+120*ease((t-.2)/1.),1.1),770+sw,1170+60*ease((t-.5)/.8),.9); return cam(bub(im,"...Per favore?",(40,300),(205,424)) if t>.06 else im,1+.07*ease(t/1.3),540,1150)
def s9(t): i=9+t*24; im=take(i); k=max(0,1-abs(i-16.5)/3.5); r=np.random.default_rng(int(i*7)); return cam(im,1+.05*eo((i-9)/5)*(i<15)+.03*k,540,500,26*k*(r.random()*2-1),26*k*(r.random()*2-1))
# ---- 12 the sign, 13 the bar, 14 the neon
SG=V.shade(V.plate("5_zenklas"),540,880,620,700,.40); SI={}
def shothole(im,x=845,y=779):
    """the bullet went here: big enough for a phone"""
    g,c=surf()
    for R0,R1,n,col in ((45,31,9,(.10,.05,.08)),(39,27,9,(.66,.56,.46)),(21,21,24,(.06,.03,.05))):
        p=[(x+(R0 if i%2 else R1)*math.cos(i*math.pi/n+.2),y+(R0 if i%2 else R1)*math.sin(i*math.pi/n+.2)) for i in range(2*n)]; c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()
    return over(im,g)
# the last run ends before the left leaf, the one he then opens
def _s11(f):
    k=R.V.fig; R.V.fig=lambda im,n,x,y,z:k(im,n,x-60-10*f,y,z)
    try: return _r11(f)
    finally: R.V.fig=k
_r11=R.s11; R.s11=_s11; R.CUT=[(_s11 if a is _r11 else a,b) for a,b in R.CUT]
def s12(t):
    t-=.17; u=min(1,max(0,t)/.33); k=int(round(17+u*9)); 
    if k not in SI: SI.clear(); SI[k]=P.sign(SG,540,880,2.05,(k-17)/9,hole=k>=26); SI[k]=shothole(SI[k]) if k>=26 else SI[k]
    w=4*math.exp(-(t-.33)*9)*math.sin((t-.33)*46) if t>.33 else 0; return cam(SI[k],1.04+.0*w,540,880,0,w*3)
BR={}
def s13(t):
    n="bar_2" if t<.10 else "bar_3"
    if n not in BR: BR.clear(); BR[n]=V.shade(X.full(n),540,1000,800,900,.75)
    r=np.random.default_rng(int(t*15)+5); return cam(BR[n],1+.10*eo(t/.45),540,1000,9*(r.random()*2-1),9*(r.random()*2-1))
NE={}
def s14(t):
    k_=int(min(92,[74,78,83,88][sum(t>=x for x in (.14,.42,.70))]+(0 if t<.98 else (t-.98)*24)))
    if k_ not in NE:
        for j in [j for j in NE if not isinstance(j,str)]: del NE[j]
        NE[k_]=V.shade(NV.neon(k_),540,860,700,760,.42 if k_>74 else .30)
    q=math.sin(t*19)*2.5*(t<.62); g=4 if t<.62 else 2 if t<.74 else 1
    if "L%d"%g not in NE: a=G.cut("bar_%d"%g); NE["L%d"%g]=pm(np.dstack([a[:,:540,:3]*.8,a[:,:540,3]])); NE["R%d"%g]=pm(np.dstack([a[:,540:,:3]*.8,a[:,540:,3]]))
    n,u,d=sq([(13,.14),(12,.07),(10,.08),(8,.08),(6,.08),(4,.12),(3,.10),(2,.10),(1,.9)],t); qd=cell("dad16",n); top=int(np.where((qd[...,3]>.5).any(1))[0][0]); e=int(110*.77); c=np.where((qd[...,3]>.5)[top+e:top+int(e*1.7)].any(0))[0]; k=1.90
    b=cv2.warpAffine(NE[k_].astype(np.float32),np.float32([[1,0,0],[0,1,-240]]),(W,H),borderMode=cv2.BORDER_REPLICATE); im=place(b,NE["L%d"%g],1.12,-250,210+q,0); im=place(im,NE["R%d"%g],1.12,745,210-q,0); im=place(im,qd,k,540-(c[0]+c[-1])/2*k,931-top*k); im=V.front(im,cv2.warpAffine(np.float32(PF),np.float32([[1,0,0],[0,1,150]]),(W,H),borderMode=cv2.BORDER_REPLICATE),1533,1559); return cam(im,1+.03*ease(t/1.3),540,900)
# ---- 15 the run (run_film_v3), OPEN on the same leaf as in the walk-in
_u=NU.u
def s15(t):
    n=int(round(t*FPS))
    if R.ST[0] is None: im=A.street("r5.png"); im=B3.put(im,np.zeros((4,4,4),np.float32),1,0,0); R.ST[0]=_u(Q.opn(im,652,985,.80))
    for f,d in R.CUT:
        if n<d: return f(n)
        n-=d
    return R.s11(15)
WK={}
def s16(t):
    i=int(min(47,t*24*1.03)); 
    if i not in WK: WK.clear(); WK[i]=V.enter(i)
    im=WK[i]; L=1.
    for a in (.34,.40,1.22): L*=.45 if a<=t<a+.045 else 1
    yy=np.linspace(1,0,H)[:,None,None]**3; return im+yy*np.float32((58,44,16))*L
LB=X.V.shade(cv2.GaussianBlur(np.zeros((H,W,3),np.float32),(0,0),1),0,0,1,1,1); _l=cv2.imread(A.K+"lob.png"); _h,_w0=_l.shape[:2]; _cw=int(_h*9/16*.62); _ch=int(_h*.62); _x=(_w0-_cw)//2; LB=cv2.resize(_l[int(_h*.2):int(_h*.2)+_ch,_x:_x+_cw],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
def low(q):
    """the bust goes on below the drawing's own cut (under the app's caption)"""
    y=int(np.where((q[...,3]>.9).any(1))[0][-1])-8; return cv2.copyMakeBorder(q[:y],0,260,0,0,cv2.BORDER_REPLICATE)
OX0,OX1,OY0,OY1,SEAM=465,1078,460,1465,771; SF=.523; LOB=83; F0=[]; LAST=(1.05,540*(1-1.05),1100*(1-1.05))
def s17(t):
    o=lev("perf2",t-.42); i=0 if t<.34 else 1; z0=1.03; b0=(540*(1-z0),1100*(1-z0)); e=min(1,max(0,(t-1.74)/(LOB/FPS-1.74))); e=e*e*(3-2*e); z1=1/SF; b1=(-z1*(SEAM-W*SF/2),-z1*((OY0+OY1)/2-H*SF/2)); z=z0*(z1/z0)**e; r=(z-z0)/(z1-z0); bx,by=b0[0]+(b1[0]-b0[0])*r,b0[1]+(b1[1]-b0[1])*r; g=ease((t-1.58)/.42)*(SEAM-OX0)
    A_=np.float32([[z,0,bx],[0,z,by]])
    if g<=0: im=cv2.warpAffine(LB,A_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    else:
        if not F0: F0.append(np.clip(o_ext(0),0,255).astype(np.float32))
        L=np.dstack([LB,np.ones((H,W),np.float32)]).astype(np.float32); gi=int(g); hw=SEAM-OX0; op=np.zeros((OY1-OY0,OX1-OX0,4),np.float32)
        if gi<hw: op[:,:hw-gi]=L[OY0:OY1,OX0+gi:SEAM]; rw=OX1-SEAM; x=hw+gi; m=max(0,rw-gi); op[:,x:x+m]=L[OY0:OY1,SEAM:SEAM+m]
        L[OY0:OY1,OX0:OX1]=op; L[...,:3]*=L[...,3:]; L=cv2.warpAffine(L,A_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        k=z*SF; ox=z*(SEAM-W*SF/2)+bx; oy=z*((OY0+OY1)/2-H*SF/2)+by; f=cv2.warpAffine(F0[0],np.float32([[k,0,ox],[0,k,oy]]),(W,H),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); im=f*(1-L[...,3:])+L[...,:3]
    if e<.62:                                                                    # he is nearest: the camera slides past him
        zz=(z/z0)**1.25; sx=-1500*max(0,(t-1.66)/.62)**2; q=place(np.zeros((H,W,3),np.float32)-1,low(fq(i,o)),1.06,-88,712) if 0 else None
        P_=low(fq(i,o)); s_=1.06*z0*zz; X_=z0*-88+b0[0]; Y_=z0*(712-9*o+(-22*math.sin(math.pi*min(1,(t-.34)/.2)) if t>.34 else 0))+b0[1]; im=place(im,P_,s_,540+(X_-540)*zz+sx,1000+(Y_-1000)*zz,1.0*math.sin(min(t,1.6)*2.6),(590,1048),1.,1+.006*math.sin(t*3.6)+.015*o)
    return bub(im,"...Perfetto.",(48,212),(200,414)) if .38<t<1.58 else im
for _m in (X,V,Y,Q,B3): 
    if isinstance(getattr(_m,'S',None),dict): _m.S.clear()
NV.S.clear(); NV.T.clear()
import gc; gc.collect()
RUN=sum(d for _,d in R.CUT[:6])
# ================ the opening out of Tomas's sheets (18:23)
from sheets import cell
TC={}
def tc(n,ref=None):
    """in-between n off the sheet "tarp", at the other sheets' size; ref: the cell whose feet it stands in"""
    if n not in TC:
        q=cell("tarp",n); z=1.10; a=q[...,3]>.5
        if n==13: TC[n]=cv2.warpAffine(q,np.float32([[z,0,309-297*z],[0,z,-44]]),(q.shape[1],q.shape[0]))
        else:
            f=lambda b:(lambda y:(np.where(b[y-14:y].any(0))[0][[0,-1]].mean(),y))(int(np.where(b.any(1))[0][-1])); x,y=f(a); X_,Y_=f(ref[...,3]>.5); TC[n]=cv2.warpAffine(q,np.float32([[z,0,X_-x*z],[0,z,Y_-y*z]]),(q.shape[1],q.shape[0]))
    return TC[n]
def sq(L,t):
    """pose list [(cell, seconds)] -> pose, time since it came, its length"""
    for n,d in L[:-1]:
        if t<d-1e-6: return n,t,d
        t-=d
    return L[-1][0],t,L[-1][1]
def spring(u,a=.05): return a*math.exp(-u*17)*math.cos(u*34)
def cen(q): m=cv2.moments((q[...,3]>.5).astype(np.uint8)); return np.array([m["m10"],m["m01"]])/max(m["m00"],1)
def prev(L,t):
    """the pose before the one of time t"""
    p=None
    for n,d in L[:-1]:
        if t<d-1e-6: return p
        t-=d; p=n
    return p
def act(im,q,k,ox,oy,foot,u,a=.05,rot=0.,dy=0.,d=None,pq=None):
    """a pose with a landing spring about its soles; just before it leaves it crouches; on its first frame a trail points to where it came from"""
    v=spring(u,a)
    if d is not None and d>.19 and d-u<.075: v-=.045*(1-(d-u)/.075)
    if pq is not None and u<.04:
        m=(cen(pq)-cen(q))*k; L=float(np.hypot(*m))
        if L>14:
            n=int(min(150,L*1.5))|1; K_=np.zeros((n,n),np.float32); c=n//2; e=m/L*(n//2); cv2.line(K_,(c,c),(int(c+e[0]),int(c+e[1])),1.,1,cv2.LINE_AA); K_/=K_.sum(); w=np.zeros((H,W,4),np.float32); r=cv2.warpAffine(q,np.float32([[k,0,ox],[0,k,oy+dy]]),(W,H)); r=cv2.filter2D(r,-1,K_[::-1,::-1],borderType=cv2.BORDER_CONSTANT)*.62; im=im*(1-r[...,3:])+r[...,:3]
    return place(im,q,k,ox,oy+dy,rot,foot,1-.6*v,1+v+(.004*math.sin(u*6) if a else 0))
def lips(im,x,y,w,o,rot=0,wide=1.1,tall=.2,px=0):
    """a talking mouth on a small figure: the skin is the median of the skin round the mouth, the patch covers only the drawn line"""
    if o<.10: return im
    b=np.clip(im,0,255).astype(np.uint8).copy(); r=int(w*.8); z=b[int(y)-r:int(y)+r,int(x)-r:int(x)+r].reshape(-1,3).astype(int); m=(z[:,2]>205)&(z[:,0]<160)&(z[:,2]-z[:,0]>70); sk=np.median(z[m],0).tolist() if m.sum()>30 else z.mean(0).tolist(); k=8; rx,ry=w*.30*(1-.12*o),w*(.09+.26*o)
    el=lambda img,cx,cy,ax,ay,c,th=-1:cv2.ellipse(img,(int(cx*k),int(cy*k)),(int(ax*k),int(ay*k)),rot,0,360,c,th,cv2.LINE_AA,3)
    # what is left of the drawn smile: only small dark marks that lie wholly round the mouth (the nose, the jaw and the ear reach out of it and stay)
    z_=np.zeros(b.shape[:2],np.uint8); cv2.ellipse(z_,(int(x*k),int((y+w*.05)*k)),(int(w*1.2*k),int(w*.68*k)),rot,0,360,255,-1,cv2.LINE_8,3); c_=b.copy(); el(c_,x+px,y,w*.5*wide,w*tall,sk)
    d_=((np.array(sk)-c_.astype(int)).max(2)>14).astype(np.uint8); n_,l_,_,_=cv2.connectedComponentsWithStats(d_); a_=np.bincount(l_.ravel(),minlength=n_); i_=np.bincount(l_[z_>0],minlength=n_); ok=(i_==a_)&(a_>1); ok[0]=False
    f_=cv2.GaussianBlur(cv2.dilate(ok[l_].astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.)[...,None]; b=(c_*(1-f_)+np.array(sk)*f_).astype(np.uint8).copy()
    el(b,x+px,y,w*.5*wide,w*tall,sk); el(b,x,y+ry*.35,rx,ry,(34,20,66)); q=np.zeros(b.shape[:2],np.uint8); el(q,x,y+ry*.35,rx,ry,255); t=b.copy(); el(t,x,y-ry*.75,rx,ry*.62,(240,244,250)); el(t,x,y+ry*1.25,rx*.75,ry*.5,(92,92,226)); f=q[...,None]/255.; b=b*(1-f)+t*f if o>.28 else b.astype(float); b=b.astype(np.uint8); el(b,x,y+ry*.35,rx,ry,(24,20,34),max(3,int(w*.06))); return b.astype(np.float32)
def tr(x,y,k,ox,oy,dy=0): return ox+x*k,oy+y*k+dy
def shad(im,cx,w,y): g,c=surf(); c.save(); c.translate(cx,y); c.scale(w,22); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.02,.02,.06,.45); c.fill(); return over(im,g)
def rays(im,x,y,r,n=8,rot=.2,w=9): g,c=surf(); c.set_source_rgb(1,.93,.6); c.set_line_width(w); [(c.move_to(x+r*.52*math.cos(i),y+r*.52*math.sin(i)),c.line_to(x+r*math.cos(i),y+r*math.sin(i)),c.stroke()) for i in np.arange(n)*2*math.pi/n+rot]; return over(im,g)
# the street side of the door
KX,KY,KD,GY=782,942,2.4,1600; EX=[]
def outside():
    if not EX:
        im=wall()*.62; d=A.door(); z=.9; q=cv2.warpAffine(d,np.float32([[z,0,KX-465*z],[0,z,KY-1272*z]]),(W,H),borderMode=cv2.BORDER_REPLICATE); x0=int(KX-465*z); im[:,x0:]=q[:,x0:]; g,c=surf(); c.rectangle(x0-46,-20,46,H); fs(c,(.17,.09,.10),9); c.rectangle(-20,GY-70,W+40,600); fs(c,(.22,.24,.36),9); c.set_source_rgb(.10,.10,.16); c.set_line_width(6)
        for a,b in ((140,20),(430,370),(730,740),(1020,1090)): c.move_to(a,GY-66); c.line_to(b,1920); c.stroke()
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=(.55+.6*np.exp(-(((xx-560)/620)**2+((yy-900)/900)**2)))[...,None]; EX.append(over(im,g)*m)
    return EX[0]
OX,OY=KX-478*KD,GY-477*KD
EXT=[(1,.10),(2,.10),(1,.10),(2,.08),(3,.24),(4,.22),(6,.07),(201,.07),(7,.22),(8,.96),(10,.30)]
def o_ext(t):
    n,u,d=sq(EXT,t); im=outside(); o=lev("perf",t-1.20) if n==8 else 0; dy=0
    if n==10:
        g=int(150*ease(u/.28)); s,c=surf(); x=KX-465*.9+540*.9; c.rectangle(x-g/2,-10,g,GY-62); c.set_source_rgb(1,.80,.45); c.fill(); im=over(im,s); im=im+np.exp(-((np.mgrid[0:H,0:W][1]-x)/(160+g))**2)[...,None].astype(np.float32)*np.float32((20,50,80))*(g/150)
    im=shad(im,330 if n<9 else 380,300 if n<6 else 230,GY); ox=OX+(60*u/.3 if n==10 else 0); im=act(im,tc(1,cell("durys",6)) if n==201 else cell("durys",n),KD,ox,OY-6*o,(270,477),u,.03 if n<3 else .06,rot=-1.5*o,d=d,pq=cell('durys',prev(EXT,t)) if (prev(EXT,t) or 0) in range(4,17) and n not in (201,) else None)
    if n==8: x,y=tr(314,126,KD,OX,OY-6*o); im=lips(im,x-1,y-35,60,min(.72,o*1.8),-10,1.12,.2)
    if n==4 and u<.16: im=rays(im,KX,KY,60+420*u)
    if n==8 and u>.04: im=bub(im,"Perfetto.",(40,130),(176,262))
    z=1; return cam(im,z,KX,KY)
# what Dad sees
SE=[]; BGX=None
# where his hair stands on the street picture (x) and how much the feet give way (y): the head is the anchor of the scene, not the soles
HEAD={("durys",12):(528,0),("durys",13):(528,0),("durys",113):(528,0),("durys",14):(520,-8),("durys",15):(500,0),("tarp",5):(504,4),("reakcijos",1):(510,-6),("tarp",6):(518,4),("reakcijos",2):(526,-4),("tarp",7):(536,-16),("reakcijos",3):(544,-24),("durys",16):(528,8)}
def hair(q):
    a=q[...,3]>.5; y=int(np.where(a.any(1))[0][0]); d=[np.where(a[i])[0] for i in range(y+6,y+44)]; return float(np.median([(x[0]+x[-1])/2 for x in d if len(x)]))
def seen(n,u,sheet="durys",o=0,lip=None,k=2.6,a=.06,d=None,pq=None,rot=1.6):
    if not SE:
        SE.append(shad(DU.back(77,None,440,seed=4),540,230,1690))
    q=tc(n,cell('reakcijos',{5:1,6:2,7:3}[n])) if sheet=='tarp' else DU.face13() if n==113 else cell(sheet,n); al=q[...,3]>.5; bot=int(np.where(al.any(1))[0][-1]); c_=np.where(al[int(bot*.70):int(bot*.84)].any(0))[0]; cx=(c_[0]+c_[-1])/2; ox,oy=540-cx*k,1690-bot*k; h=HEAD.get((sheet,n)); ox,oy=(ox,oy) if h is None else (h[0]-hair(q)*k,oy+h[1]); a,pq,rot=(a,pq,rot) if h is None else (0,None,0); im=act(SE[0] if BGX is None else BGX,q,k,ox,oy,(cx,bot),u,a,rot=rot*o,d=d,pq=pq)
    if lip: x,y=tr(lip[0],lip[1],k,ox,oy); im=lips(im,x,y,lip[2]*k*.95,o,lip[3],1.2,.24)
    return im
def o_tada(t): n,u,d=sq([(10,.07),(11,.10),(12,.5)],t); im=seen(n,u,d=d if n<12 else None,pq=cell('durys',{11:10,12:11}.get(n,10)) if n>10 else None); return cam(im,1.12-.12*eo(t/.25),540,900)
def o_frz(t):
    n,u,d=sq([(13,.16),(14,.4)],t); im=seen(n,u,a=.09,d=d if n==13 else None,pq=cell('durys',13) if n==14 else None); j=5*math.exp(-u*5)*math.sin(u*70) if n==14 else 0; return cam(im,1+(.12*eo(u/.14) if n==14 else 0),540,560,j)
CIAO=[("durys",15,.10,None),("tarp",5,.09,None),("reakcijos",1,.55,(319,129,30,8)),("tarp",6,.0667,None),("reakcijos",2,.0667,None),("tarp",7,.0667,None),("reakcijos",3,.45,(334,148,32,4)),("tarp",7,.09,None),("reakcijos",3,.24,(334,148,32,4)),("durys",16,.3,None)]
def o_ciao(t):
    o=max(lev("ciao",t-.10),lev("open",t-.92)); T=t
    pq=None
    for sh,n,d,l in CIAO:
        if T<d-1e-6 or n==16: break
        T-=d; pq=cell(sh,n) if sh!='tarp' else None
    im=seen(n,T,sh,o,l,a=.022,rot=0.,d=None,pq=pq); return bub(im,"Ciao! Are you open?",(56,130),(232,232)) if t>.08 else im
# Dad: cards down, the revolver up
def dadp(name,n,k):
    q=cell(name,n); al=q[...,3]>.5; top=int(np.where(al.any(1))[0][0]); e=int(110*k/2.17*2.17/k*(1 if name=="dad8" else .77)); c=np.where(al[top+e:top+int(e*1.7)].any(0))[0]; return q,540-(c[0]+c[-1])/2*k,460-top*k
def dadt(name,n,t,z=1.,ember=.6):
    k=2.17 if name=="dad8" else 652/231; q,ox,oy=dadp(name,n,k); im=K.glow(CG,905,994,40,(1,.45,.1),ember); im=place(im,q,k,ox,oy); im=V.front(im,PF,1383,1409); im=cam(im,z,540,900); w=70; im[:,:w]=cv2.resize(LF[:,:540],(w,H),interpolation=cv2.INTER_AREA)*.5; im[:,W-w:]=cv2.resize(LF[:,540:],(w,H),interpolation=cv2.INTER_AREA)*.5; return im
def o_cards(t): return dadt("dad16",1,t,1,.45+.3*math.sin(t*9))
def o_gun(t):
    n,u,d=sq([(2,.07),(3,.08),(4,.07),(6,.08),(8,.08),(10,.08),(12,.07),(13,.3)],t); im=DU.dad_close(1.86,False,n) if n<13 else DU.dad_aim(1.86,dq(0,False)); return cam(im,1+(.06*math.exp(-u*14) if n==13 else 0),410,900)
def o_no1(t): o=lev("no",t-.06); z=1.90; im=DU.dad_aim(z,dq(o,.70<t<.79)); return bub(im,"No.",(56,200),(176,330)) if t>.04 else im
# ---- the new opening (Tomas 1 Jan): lock, palm, the lion splits, his smile is later than his eyes
def dr(L,t):
    """L: (film frames, drawing ...); the drawing that stands at time t and its number"""
    n=int(t*30+1e-4)
    for k,x in enumerate(L):
        if n<x[0]: return k,x
        n-=x[0]
    return len(L)-1,L[-1]
LOCK=[(3,.0,0,0),(2,.28,0,0),(2,.10,0,0),(2,.30,0,0),(1,.55,0,0),(2,1.,1.,9),(2,1.,.4,-6),(9,1.,.1,0)]
def o_lock(t): k,(f,a,c,dy)=dr(LOCK,t); return cam(DU.macro(a,c,seed=k),1 if c<.3 else 1.04,540,900,0,dy)
def o_perf(t): return o_ext(t+.84)
# he gets away and arrives: runs in, skids, looks back, wipes his brow, puts his hair right. The lion is beside him all the time       frames, sheet, pose, x
ARR=[(3,"reakcijos",7,-130),(3,"reakcijos",6,40),(3,"reakcijos",7,190),(2,"reakcijos",5,285),(15,"reakcijos",5,318),(4,"reakcijos",14,325),(9,"reakcijos",13,325),(9,"reakcijos",15,325)]
def o_arr(t):
    k,(f,sh,n,x)=dr(ARR,t); q=cell(sh,n); al=q[...,3]>.5; bot=int(np.where(al.any(1))[0][-1]); ox=x-hair(q)*KD; oy=GY-bot*KD
    im=shad(outside(),x-10,210,GY); im=place(im,q,KD,ox,oy); u=t-sum(a[0] for a in ARR[:k])/FPS
    if k==3 or (k==4 and u<.1): im=puff(im,x+150,GY-10,(k-3)*2+u*20)
    return bub(im,"Basta!",(40,150),(x/2+8,BY[0])) if k in (3,4,5) else im
BY=[300]
def puff(im,x,y,a):
    g,c=surf()
    for i,(dx,r) in enumerate(((0,52),(74,38),(132,25))): c.arc(x+dx+a*9,y-r*.5-a*3,r+a*2,0,7); c.set_source_rgb(.06,.05,.08); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(.62,.60,.64); c.fill()
    return over(im,g)
# palm, lean, it does not move, a pull back, the hit, it gives           frames, door, lean, squash
PSH=[(3,0,1,-70,0),(6,0,2,0,0),(2,0,3,0,2),(5,0,3,0,0),(2,2.5,4,2,3),(2,2.5,4,-2,0),(2,2.5,4,3,3),(6,0,5,0,0),(5,0,6,-130,0),(1,0,7,-40,0),(4,5,"squash",6,12),(2,20,8,60,-6),(3,42,8,170,0)]
def o_push(t): k,(f,th,p,dx,sh)=dr(PSH,t); return cam(DU.push(th,p,dx,seed=k),1,540,960,0,sh)
def when_p(k): return sum(x[0] for x in PSH[:k])/30
# the lion splits and stands; then the leaves slam open, too far, and come back; he throws his arms and jumps for joy
FRN=[(2,38,10,0),(6,44,11,0),(4,42,12,0),(2,70,12,-8),(2,99,13,0),(2,84,14,-26),(3,91,14,-44),(2,88,14,-16),(9,88,13,0)]
def o_front(t): k,(f,th,p,dy)=dr(FRN,t); return cam(DU.front(th,p,dy=dy,seed=k),1,540,800,0,8 if k==4 else -4 if k==5 else 0)
TRI=[(2,58),(2,84),(2,73),(2,79),(40,77)]
def o_tri(t):
    global BGX
    k,(f,th)=dr(TRI,t); BGX=shad(DU.back(th,None,440,seed=k),540,230,1690); n,u,d=sq([(12,.30),(13,.4)],t); im=seen(n,u,a=.03 if n==13 else .05,d=None); BGX=None; return im
def o_blink(t): return DU.wob(DU.dad_close(1.72,.16<t<.34),0,2.6,0)
def o_fall(t): n,u,d=sq([(13,.24),(113,.26),(14,.9)],t); return cam(seen(n,u,a=.0 if n!=14 else .05,d=None),1,540,620)
# the window
KW=2.55; WX,WY=1058-523*KW,1742-480*KW; WB=[]
WIN_=[(1,.14),(2,.0667),(3,.20),(6,.20),(9,.2667),(10,.0667),(11,.20),(211,.0667),(13,.1333),(14,.80),(15,.20)]
NOW=sum(d for _,d in WIN_[:9])+.04
SASH={1:258,2:257,3:255,6:212,9:226,10:190}
from window_split import fig,plate
def o_win(t):
    """wall, room, window: still. Only the sash slides, only Filipe moves"""
    n,u,d=sq(WIN_,t); px=lambda x:int(WX+(x*1.06+51)*KW); py=lambda y:int(WY+y*1.06*KW); x0,x1,y0,y1=px(272),px(440),py(48),py(290); h=int(W*(y1-y0)/(x1-x0)); hard=n in (3,6,9)
    f=lambda q,g:cv2.resize(cv2.warpAffine(np.float32(np.clip(q,0,255)),np.float32([[1,0,0],[0,1,330]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[:h],(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)*g
    if not WB: WB.append(f(V.shade(V.plate("2_langas"),540,700,560,900,.34),.5)); WB.append({})
    im=W5.copy(); im[y0:y1,x0:x1]=f(inside(t),1.) if n in (14,15) else WB[0]; p=prev(WIN_,t); b0=SASH.get(p,258); b=SASH.get(n)
    if b is not None: b=b0+(b-b0)*eo(u/.10); b+=1.4*math.sin(t*80) if hard else 0
    elif n==11 and u<.07: b=190-22*u/.07
    kb=None if b is None else round(b*2)/2
    if kb not in WB[1]: WB[1][kb]=plate(kb)
    im=place(im,WB[1][kb],KW,WX,WY); j=(4*math.sin(t*95),3*math.sin(t*71)) if hard else (0,0); o=lev("now",t-NOW) if n==14 else 0
    im=shad(im,300,230,1742); im=act(im,tc(11,fig(11)) if n==211 else fig(n),KW,WX+j[0],WY+j[1]-5*o,(270,480),u,.07 if n in (11,15) else .04,d=d if n<14 else None,pq=fig(p) if p and p<200 and n in (6,10,11,13,14,15) else None)
    if n==14: x,y=tr(334,197,KW,WX,WY-5*o); im=lips(im,x+1,y-39,54,o,8,1.45,.24,-15)
    if n==11 and u<.14: im=rays(im,(x0+x1)//2,y0-10,120+900*u,7,.0,10)
    if n==3: im=B3.sweat(im,330,900-60*u,.8)
    if n==14: im=bub(im,"And now?",(40,290),(204,404))
    return im
def o_no2(t):
    o=lev("no",t-.24); k=max(0,1-abs(t-.12)/.05); im=over(inside(t+.4,o),FR); im=cam(im,1+.035*k,430,1000); return bub(im,"No.",(56,120),(172,335)) if t>.22 else im
# the rope: he hangs beside it (never through his head); the fall has weight
KR=2.75; TALL=[]; HC={}
def hang(n):
    """side sheet pose n without the window that is drawn behind his legs in 13-15"""
    if n in HC: return HC[n]
    q=cell("virve_sonas",n,solo=False).copy(); c=q[...,:3]/np.maximum(q[...,3:],.02); op=q[...,3]>.3; X_=np.arange(q.shape[1])[None]>372
    blue=(c[...,0]-c[...,2]>4)&(c.max(2)>120)&op&X_; blue=cv2.morphologyEx(blue.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); warm=(c[...,2]-c[...,0]>8)&(c.max(2)>120)&op; dark=(c.max(2)<95)&op
    shoe=cv2.dilate(cv2.morphologyEx(dark.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),np.ones((5,5),np.uint8)); body=(cv2.dilate(warm.astype(np.uint8),np.ones((9,9),np.uint8))|shoe)
    m=op&~((X_)&((blue>0)|((cv2.dilate(blue,np.ones((13,13),np.uint8))>0)&(body==0)))); k,l,st,_c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); m=(l==1+int(np.argmax(st[1:,4]))).astype(np.float32); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),(0,0),.6); HC[n]=q*np.where(X_,m,1.)[...,None]*(1 if n<13 else 1); return HC[n]
def tall():
    """the club from its ceiling down to the table, three sheets high; g: the guests calm / flinching"""
    if not TALL:
        c=V.plate("2_langas")[:400]; w=V.plate("5_zenklas")[:840]*np.float32((.8,.8,.8)); w2=cv2.flip(w,0)
        for i in (1,2):
            r=X.full("poker_%d"%i); t=np.vstack([c,w2,w,r]).astype(np.float32); y=np.arange(t.shape[0])[:,None,None]/t.shape[0]; TALL.append(cv2.GaussianBlur(t*(.26+.34*y),(0,0),6))
    return TALL
def fallsim():
    """his height on the rope: a cool slide, the grip slips and gravity takes him, the hands brake, the rope gives and swings back. The camera follows late"""
    dt=1/240; y,v,c,cv_=0.,820.,0.,0.; P=[]; ys=None
    for i in range(int(3.2/dt)):
        t=i*dt
        if t<.42: v=820.
        elif t<.86: v+=9000*dt                                               # free fall
        elif v>420 and ys is None: v-=(4800/.10)*dt                        # the hands burn, the brake
        else:
            if ys is None: ys=(t,y,v)
        if ys is None: y+=v*dt; Y_=y
        else: u=t-ys[0]; Y_=ys[1]+78*math.exp(-5.2*u)*math.sin(19*u)
        w=14. if t>.30 else 0.; a=w*w*(Y_-c)-1.55*w*cv_; cv_+=a*dt; c+=cv_*dt; P.append((t,Y_,c,ys is not None))
    return P,ys[0]
FALL,TS=fallsim(); TOP=[0]
ROPE=[(2,.24),(3,.15),(213,.07),(4,.06),(6,.12),(7,.12),(6,.10),(8,.07),(9,.13),(10,.10),(11,.14),(112,.3)]
def rope_at(n,T,o=0,lean=0.):
    """T: seconds since he let himself in; n>100: the side sheet"""
    p=FALL[min(len(FALL)-1,int(T*240))]; he,ca=p[1],p[2]; end=FALL[-1][1]; bg=tall()[1 if TS<T<TS+.75 else 0]; h=bg.shape[0]; top=np.clip(h-H-(end-ca),0,h-H); vel=(FALL[min(len(FALL)-1,int(T*240)+8)][2]-p[2])*30
    im=cv2.warpAffine(bg,np.float32([[1,0,0],[0,1,-top]]),(W,H),flags=cv2.INTER_LINEAR); bl=int(min(90,abs(vel)/60)); im=cv2.blur(im,(1,bl)) if bl>4 else im.copy()
    q=tc(13) if n==213 else hang(n-100) if n>100 else cell("virve",n); g=lambda r:np.where(q[r[0]:r[1],200:420,3].mean(0)>.5)[0]+200; f=lambda a,e:a.mean() if len(a) else e; r0=f(g((2,12)),309); r1=f(g((498,508)),r0); cx=570; cy=235+(he-ca)-(620 if False else 0); s,c=surf()
    for a,b,x in ((-20,cy+10,cx),(cy+(512 if n!=213 else 488)*KR-12,H+20,cx+(r1-r0)*KR)):
        if b>a:
            c.rectangle(x-15,a,30,b-a); fs(c,(.85,.64,.34),7); c.set_source_rgb(.55,.36,.16); c.set_line_width(5); y=-20-(top%44)
            while y<b-26:
                if y>=a: c.move_to(x-12,y+26); c.line_to(x+12,y); c.stroke()
                y+=44
    L=np.zeros((H,W,4),np.float32); r=A.arr(s) if hasattr(A,"arr") else None; r=r.astype(np.float32).copy(); r[...,3]/=255; L=r; k=cv2.warpAffine(q,np.float32([[KR,0,cx-r0*KR],[0,KR,cy]]),(W,H),flags=cv2.INTER_LINEAR); L=k+L*(1-k[...,3:])
    u=T-TS; ang=lean+(2.6*math.exp(-1.5*u)*math.sin(5.2*u) if u>0 else .5*math.sin(T*6)); M=cv2.getRotationMatrix2D((cx,-1500),ang,1.); L=cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_LINEAR); im=im*(1-L[...,3:])+L[...,:3]
    if o and n==115: x,y=M@np.array([cx+(270-r0)*KR,cy+194*KR,1.]); im=lips(im,x-2,y,74,o,-4,1.16,.24,-7)
    if vel>1700:
        s,c=surf(); c.set_source_rgba(1,.93,.85,min(.75,vel/6000)); c.set_line_width(8); z=np.random.default_rng(int(T*30))
        for x in (90,200,330,860,960,1030): y=z.random()*1500; c.move_to(x,y); c.line_to(x,y+vel*.07+80*z.random()); c.stroke()
        im=over(im,s)
    return im
def o_rope(t): n,u,d=sq(ROPE,t); return rope_at(n,t)
FAV=[(114,.18),(115,.78),(113,.09),(115,.12),(113,.09),(115,.9)]
def o_fav(t):
    n,u,d=sq(FAV,t); o=lev("fav",t-.18) if n==115 else 0; g=3.4*math.exp(-.35*t)*math.sin(5.2*t+.5); im=rope_at(n,2.0+t,o,g); M=cv2.getRotationMatrix2D((570,-1500),g,1.); f=lambda x,y:M@np.array([x,y,1.])
    a,b=f(560,560+150*ease(t/1.)),f(215,640+140*ease((t-.3)/1.)); im=B3.sweat(B3.sweat(im,a[0],a[1],1.),b[0],b[1],.9); z=1; im=cam(im,z,460,640); q=f(498,690); q=(460+(q[0]-460)*z,640+(q[1]-640)*z); return bub(im,"...Per favore?",(70,160),(q[0]/2,q[1]/2)) if t>.16 else im
def o_top(t): return cam(take(8*ease(t/.5)*.95),1.14-.14*eo(t/.35),540,800)
def s14b(t):
    im=s14(t); p=sum(math.exp(-(t-x)*10) for x in (.14,.42,.70) if t>=x); return cam(im*(1+.22*min(1,p)),1+.035*min(1,p),540,760)
sys.modules["film_v6"]=sys.modules[__name__]; import duru_v6 as DU
L_=[("ext",o_ext,13),("lock",o_lock,15),("perf",o_perf,32),("push",o_push,43),("front",o_front,32),("tri",o_tri,18),("blink",o_blink,17),("fall",o_fall,27),("gun",o_gun,20),("ciao",o_ciao,58),("no1",o_no1,24),("win",o_win,70),("no2",o_no2,29),("rope",o_rope,48),("top",o_top,15),("fav",o_fav,41),("shot",s9,28),("sign",s12,25),("bar",s13,14),("neon",s14b,39),("run",s15,RUN),("arr",o_arr,sum(a[0] for a in ARR))]
CUT=[(f,d) for _,f,d in L_]; N=sum(d for _,d in CUT); T0=[sum(d for _,d in CUT[:i])/FPS for i in range(len(CUT)+1)]; I={n:T0[i] for i,(n,_,_) in enumerate(L_)}
START=int(round(I['shot']*FPS))-10
def when(L,n):
    t=0
    for m,d in L:
        if m==n: return t
        t+=d
# ---------------- sound
tt=R.tt; bp=R.bp; rng=np.random.default_rng(11)
def click(f=2600,d=.05): t=tt(d); return (np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.53*t)*.3+rng.normal(size=len(t))*.35)*np.exp(-t*140)
def clack(): t=tt(.16); return (np.sin(2*np.pi*420*t)*.7+np.sin(2*np.pi*1180*t)*.4)*np.exp(-t*45)+np.pad(click(1700),(0,len(t)-int(.05*S)))
def creak(d): t=tt(d); f=170+90*t/d; s=sg.sawtooth(2*np.pi*np.cumsum(f)/S); return bp(s*(.5+.5*np.sin(2*np.pi*23*t))**2,350,2600)*np.sin(np.pi*t/d)*.8
def ring(fr,d,k): t=tt(d); return sum(np.sin(2*np.pi*f*t)*g for f,g in fr)*np.exp(-t*k)
def sound():
    run=R.sound(R.temp_voice); fx=np.zeros(int(N/FPS*S)+3*S); vo=np.zeros_like(fx)
    def add(b,t,a,g=1.): i=int(t*S); a=a[:max(0,len(b)-i)]; b[i:i+len(a)]+=a*g
    for k,s,t,g in (("perf","perf",.36,1.),("ciao","ciao",.10,.90),("open","ciao",.92,.90),("no","no1",.06,.70),("now","win",NOW,.90),("no","no2",.24,.70),("fav","fav",.18,.90)): add(vo,I[s]+t,VO[k],g)
    pop=lambda t,g=.25:add(fx,t,(lambda q:np.sin(2*np.pi*(300+900*q/.09)*q)*np.exp(-q*38))(tt(.09)),g)
    cloth=lambda t,g=.2,d=.12:add(fx,t,bp(rng.normal(size=int(d*S)),900,5200)*np.sin(np.pi*tt(d)/d)**2,g)
    for t in (.02,.10,.20,.30): add(fx,t,click(2200+900*rng.random()),.26)
    e=I["lock"]; [add(fx,e+x,click(h,.03),g) for x,h,g in ((-.33,2300,.10),(-.20,2500,.10),(.04,2100,.16),(.15,2600,.14),(.22,1800,.16))]; add(fx,e+.32,clack(),.60); add(fx,e+.34,ring(((2093,.4),(3136,.25)),.5,9),.13); e=I["perf"]; cloth(e+.02); cloth(e+.16,.42); add(fx,e+.24,R.whoosh(.10),.2)
    e=I["push"]; add(fx,e+when_p(1),ring(((150,.9),(230,.5)),.16,24),.42); add(fx,e+when_p(2),creak(.12),.16); add(fx,e+when_p(4),creak(.20),.30); cloth(e+when_p(4),.3); q=tt(.20); add(fx,e+when_p(7),np.sin(2*np.pi*(620+900*q/.2)*q)*np.hanning(len(q)),.14); add(fx,e+when_p(8),R.whoosh(.16),.24); add(fx,e+when_p(10),ring(((62,1.),(98,.7),(150,.3)),.34,12),.90); add(fx,e+when_p(10),clack(),.30); add(fx,e+when_p(11),creak(.18),.30)
    yl=rd("filipe_riksmai.wav")[int(7.04*S):int(7.50*S)]; yl=yl/np.abs(yl).max()*np.minimum(1,(len(yl)-np.arange(len(yl)))/(.06*S)); add(vo,e+when_p(11),yl,.42); e=I["front"]; add(fx,e-.02,R.whoosh(.20),.26); add(fx,e+.40,R.whoosh(.18),.36); add(fx,e+.52,ring(((523.25,.4),(659.25,.4),(783.99,.4)),.55,5),.14); add(fx,e+.50,ring(((82,.9),(120,.5)),.3,14),.5); add(fx,I["tri"]+.02,R.step(1.3),.4); cloth(I["tri"]+.05,.3)
    pop(I["fall"]+.24,.30); cloth(I["fall"]+.50,.22); add(fx,I["gun"]+.07,R.whoosh(.09),.2); add(fx,I["gun"]+.12,click(900),.25); add(fx,I["gun"]+.26,ring(((1900,.4),(2900,.3)),.3,18),.16); add(fx,I["gun"]+.50,clack(),.42)
    for x in (.10,.76,.98): cloth(I["ciao"]+x,.18)
    w=I["win"]; g_=lambda d,a,b:(lambda q:sg.sawtooth(2*np.pi*np.cumsum(a+(b-a)*q/d+18*np.sin(2*np.pi*13*q))/S)*np.sin(np.pi*q/d))(tt(d))
    for n,a,b in ((3,95,130),(6,110,170),(9,130,230)): add(fx,w+when(WIN_,n),bp(g_(.26,a,b),200,2600),.20)
    add(fx,w+when(WIN_,11),R.whoosh(.14),.5); add(fx,w+when(WIN_,11)+.05,clack(),.85); add(fx,w+when(WIN_,11)+.05,ring(((620,.5),(1310,.3)),.5,9),.22); add(fx,w+when(WIN_,13),bp(rng.normal(size=int(.2*S)),1200,4200)*np.sin(np.pi*tt(.2)/.2)**2,.22); pop(w+when(WIN_,15),.30)
    add(fx,I["no2"]+.10,click(1500),.5); add(fx,I["no2"]+.13,clack(),.60)
    r=I["rope"]; q=tt(.44); add(fx,r+.02,bp(rng.normal(size=int(.42*S)),500,1800)*.35,.20); add(fx,r+.42,bp(rng.normal(size=len(q)),700,4200)*(q/.44)**1.8,.55); add(fx,r+.84,bp(rng.normal(size=int(.14*S)),1800,7000)*np.sin(np.pi*tt(.14)/.14),.45)
    v=rd("filipe_riksmai.wav"); f=v[int(.10*S):int(.58*S)]; f=f/np.abs(f).max(); f=f*np.minimum(1,(len(f)-np.arange(len(f)))/(.05*S)); add(vo,r+.50,f,.50); add(fx,r+TS,ring(((88,.9),(132,.5)),.35,14),.7); [add(fx,r+TS+x,creak(.18),g) for x,g in ((.10,.16),(.42,.12),(.75,.08))]; pop(I["fav"]+.02,.3); add(fx,I["fav"]+.5,creak(.5),.05)
    c=I["shot"]; add(fx,c+.10,clack(),.36); add(fx,c+(15-9)/24,R.gun(1.),1.0)
    for d,p in ((.27,1.),(.34,1.13),(.43,.9)): add(fx,I["sign"]+d-.05,R.whoosh(.10),.22)
    add(fx,I["sign"]+.12,R.ric(3300,1000,.5),.16); add(fx,I["sign"]+.50,clack(),.55); add(fx,I["sign"]+.50,ring(((540,.5),(910,.3)),.4,12),.16)
    f0,_=sf.read(OUT+"voices/filipe_riksmai.wav")
    # the guests (Runway, 1 Jan): the table gasps on the shot and yelps twice; the pair at the bar, over when the neon takes the picture
    def piece(n,a,b,fo): v=rd(n)[int(a*S):int(b*S)].copy(); k=len(v); return v*np.minimum(1,np.arange(k)/(.004*S))*np.minimum(1,(k-np.arange(k))/(fo*S))
    b_=c+(15-9)/24+.05; add(fx,b_,piece("sveciai_stalas.wav",0,.62,.16),.30); add(fx,b_+.56,piece("sveciai_stalas.wav",1.19,1.72,.10),.30); add(fx,I["bar"],piece("sveciai_pora.wav",0,.92,.46),.50)
    for x,p in ((.14,1.),(.42,1.12),(.70,1.26)): q=tt(.5); add(fx,I["neon"]+x,(np.sign(np.sin(2*np.pi*120*p*q))*.35*np.exp(-q*5)+ring(((880*p,.5),(1320*p,.3)),.5,9)[:len(q)]),.16); add(fx,I["neon"]+x,click(1700*p),.40)
    w=I["arr"]; [add(fx,w+x,R.step(),.36) for x in (.0,.10,.20)]; add(fx,w+.30,bp(rng.normal(size=int(.24*S)),700,3600)*np.exp(-tt(.24)*11),.42); b_=rd("A6_basta.wav"); add(vo,w+.36,b_/np.abs(b_).max(),1.5)
    for x,(a,b) in zip((1.04,1.20),((3.02,3.24),(4.64,4.88))): v=f0[int(a*S):int(b*S)]; add(vo,w+x,v/np.abs(v).max()*np.hanning(len(v)),.26)
    cloth(w+1.02,.25); cloth(w+1.32,.3)
    # the club's music (temporary bed): dull through a shut door, open when he looks in, dead on the shot
    subprocess.run(["ffmpeg","-v","error","-y","-ss","0","-t","16","-i",OUT+"voices/temp_bolero.mp3","-ac","1","-ar","48000","/dev/shm/k/bol.wav"],check=True); m,_=sf.read("/dev/shm/k/bol.wav"); e=I["shot"]+.25; m/=np.abs(m).max(); pre=m[:int(1.0*S)]; m=m[int(1.0*S):int((1.0+e)*S)]; lo=sg.sosfilt(sg.butter(4,300,fs=S,output='sos'),m); x=np.arange(len(m))/S; o=np.zeros(len(m)); E_=lambda n:I[n]+dict((k,d) for k,_,d in L_)[n]/FPS
    lv=lambda a,b,g:np.clip((x-a)/.08+1e-9,0,1)*np.clip((b-x)/.05,0,1)*g
    for a,b,g in ((I["push"]+when_p(11),E_("push"),.5),(I["front"],E_("front"),1.),(I["tri"],E_("tri"),.8),(I["blink"],E_("blink"),1.),(I["fall"],I["fall"]+.24,.7),(I["fall"]+.24,E_("fall"),.22),(I["gun"],E_("gun"),1.),(I["ciao"],E_("ciao"),.5),(I["no1"],E_("no1"),1.),(I["win"]+when(WIN_,11),E_("win"),.5),(I["no2"],E_("no2"),1.),(I["rope"],E_("fav"),.8),(I["shot"],e,1.)): o=np.maximum(o,lv(a,b,g))
    bed=(lo*1.5*(1-o)+m*o)*.20; z=int(.02*S); bed[-z:]*=np.linspace(1,0,z); lp=sg.sosfilt(sg.butter(4,300,fs=S,output='sos'),pre)*1.5*.20*np.clip(np.arange(len(pre))/(.35*S),0,1); a_=int(N/FPS*S)-len(pre); fx[a_:a_+len(pre)]+=lp[:len(fx)-a_];
    v=sg.sosfiltfilt(sg.butter(1,14,fs=S,output="sos"),np.abs(vo)).clip(0); fx[:len(bed)]+=bed; d=1-.55*np.clip(v/.08,0,1); mix=fx*d+vo; i=int(I["run"]*S); run=run[:int((RUN/FPS+.10)*S)].copy(); z=int(.14*S); run[-z:]*=np.linspace(1,0,z); mix[i:i+len(run)]+=run*.92; q=tt(N/FPS); mix[:len(q)]+=bp(rng.normal(size=len(q)),70,300)*.016
    sf.write("/dev/shm/k/fvo.wav",vo,S); sf.write("/dev/shm/k/ffx.wav",fx*d,S); return np.roll(np.tanh(mix[:int(N/FPS*S)]*1.15)/1.05,-int(START*S/FPS))
if __name__=="__main__":
    print("N",N,round(N/FPS,2),[round(x,2) for x in T0])
    import sheets
    def import_clear(): sheets._.clear(); TC.clear(); SE.clear(); EX.clear(); WB.clear(); TALL.clear(); HC.clear(); R.CL.clear()
    ONES=(o_rope,o_top,s9,s15,s16,o_lock,o_push,o_front)
    def frame(n):
        for f,d in CUT:
            if n<d: return f((n if f in ONES or (f is s17 and n>46) else n//2*2)/FPS)
            n-=d
    if len(sys.argv)>2: 
        T=[cv2.resize(np.clip(frame(int(n)),0,255).astype(np.uint8),(300,533),interpolation=cv2.INTER_AREA) for n in [(int(x)+START)%N for x in sys.argv[2].split(",")]]; T+=[T[0]*0]*(-len(T)%8); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)])); sys.exit()
    sf.write("/dev/shm/k/film.wav",sound(),S); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OW*16//9}","-r","30","-i","-","-i","/dev/shm/k/film.wav","-af","volume=4dB,aresample=192000,alimiter=limit=0.63:level=0:attack=.3:release=40,aresample=48000","-ar","48000","-c:v","libx264","-crf",CRF,"-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[1]],stdin=subprocess.PIPE)
    for m in range(N):
        n=(m+START)%N
        if n==0: import_clear(); TK.clear(); F_.clear(); NE.clear(); BR.clear(); SI.clear(); D_.clear()
        if n==int(round(I["win"]*FPS)): DU.S.clear(); D_.clear()
        if n==int(round(I["run"]*FPS)): import_clear(); TK.clear(); F_.clear(); NE.clear(); BR.clear(); SI.clear(); WIN.clear(); G._c.clear()
        p.stdin.write(cv2.resize(np.clip(frame(n),0,255).astype(np.uint8),(OW,OW*16//9),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()
