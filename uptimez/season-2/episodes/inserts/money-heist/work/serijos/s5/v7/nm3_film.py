"""Not Mine (money heist 5), moving draft 3, with Tomas's new drawings and his clip of Pam, after the two audits of 2 Jan 2027.   . /tmp/cv/env.sh; OW=540 python3 nm2_film.py OUT.mkv a-b | nm2_film.py SHEET.png t,t,t | nm2_film.py kadrai | lapas
   What is new is here; the rest is ../v5/nm_film.py (drawn by ../v2 to ../v4)."""
import sys,inspect; ME9="/home/claude/ag/heist/serijos/s5/v7/"; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v5")
import nm_film as F; from nm_film import *; import soundfile as sf
_st,_pt=NB._st,NB._pt; AF=F.AF; ME8=F.ME8=ME9; _c=F.__dict__; HUS=F.hus
F.T.clear(); F.T.update(ask=0.,me=1.40,vale=2.44,son=3.24,sip=4.18,shot=4.80,pam=6.06,lens=7.76,suz=9.46,cain=10.80,run=12.14,reach=13.14,hole=14.72,lion=15.74,club=17.54,end=21.54); T=F.T; F.TS=TS=4.90; F.SC=SC=[k for k in T if k!="end"]
W_={n:sf.read(ME9+"balsai/%s.wav"%n) for n in ("vale","son","suzan","cain","open")}; SAY=dict(vale=T["vale"]+.03,son=T["son"]+.10,suzan=T["suz"]+.14,cain=T["cain"]+.30,open=T["club"]+2.62)
def lev(n,t):
    """how open a mouth is at t: 0 shut, .5, 1"""
    a,r=W_[n]; i=int((t-SAY[n])*r)
    if not 0<=i<len(a): return 0.
    e=np.sqrt((a[max(0,i-r//60):i+r//40]**2).mean())/(np.sqrt((a**2).mean())*1.5); return 0. if e<.22 else .5 if e<.72 else 1.
def rgb(c): return tuple(float(v)/255 for v in c[::-1][:3])
def lips(s,x,y,w,o,skin,rot=0,cov=(.60,.17),teeth=True):
    """a talking mouth over the drawn shut one"""
    if o<=0: return s
    def f(c):
        E=lambda rx,ry,dy=0:(c.save(),c.translate(0,dy),c.scale(rx,ry),c.new_path(),c.arc(0,0,1,0,7),c.restore())
        c.translate(x,y); c.rotate(rot); E(w*cov[0],w*cov[1]); c.set_source_rgb(*skin); c.fill(); rx,ry=w*(.40-.07*o),w*(.09+.20*o); E(rx,ry,ry*.25); c.set_source_rgb(.24,.07,.10); c.fill_preserve(); c.save(); c.clip()
        if teeth: c.rectangle(-rx,-ry,2*rx,ry*.72); c.set_source_rgb(.98,.97,.94); c.fill()
        if o>.6: E(rx*.62,ry*.5,ry*1.12); c.set_source_rgb(.86,.36,.38); c.fill()
        c.restore(); E(rx,ry,ry*.25); c.set_source_rgb(*INK); c.set_line_width(w*.065); c.stroke()
    return s.pt(f)
# ---------- plates: Cain's own side window stays shut; he comes out at the dentist's
DARKP=("pat","boy","valesw","suz4","don","robot","pam:16")
F.PLATES.update(R0=lambda:HUS(set(),ppl=("otto:225",)+DARKP),R2=lambda:HUS({(0,2)},act={(0,2)},ppl=("otto:225",)+DARKP),R3=lambda:HUS({(0,3)},act={(0,3)},ppl=("otto:225",)+DARKP),R4=lambda:HUS({(0,4)},act={(0,4)},ppl=("otto:225",)+DARKP),R4d=lambda:HUS({(0,4)},dim=.62,ppl=("otto:225",)+DARKP))
# ---------- 1, 2, 5: the street. The talk: two men, the post only an edge. The shot: the whole lamp
TALK=(24,1004,354); WIDE=(MX0,MY0,MW)
def st_rot(s,P,k,a,x,y,rot): z=min(1.,k*s.k); P=P if z==1 else cv2.resize(P,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); return s.st(P,k/z,a[0]*z,a[1]*z,x,y,rot)
def new(s,n,k,a,x,y,rot=0): return st_rot(s,pic(n),k,a,x,y,rot)      # one of Tomas's new drawings, whole: its point a on x,y
def hitz2(s,x,y,k): return W4.hitz(s,x,y,k)
HOP=(0,-7,-11,-9,-4,1,0)
def street(t):
    f=int(round((t-TS)*30)); L=D2.lamp_state(f) if f>=0 else dict(state="ON",light=True,sparks=False); hit=f>=0; talk=t<T["vale"]
    def mk(s):
        if L["light"]: glow(s)
        carin(s)
        if not L["light"]: s.q=dusk(s.q,NIGHT)
        return s
    k=("A2" if hit else "A") if L["light"] else "D"; s=still(k+("/tk" if talk else "/st"),mk,*(TALK if talk else WIDE))
    if not hit and int(t/.24)%2==0: eyes(s)
    if not L["light"]: s.tint=FIG
    if t<T["me"]: nseat_(s,118,-1.6*(int(t/.20)%2))
    elif talk: wave(s,16 if t<T["me"]+.10 else 15)
    elif not hit: nseat(s,118)
    else:
        h=HOP[min(f//2,6)]; nseat_(s,118 if f<2 else 507,h) if f<14 else new(s,'filipe_k8',.262,(111,405),HX+4,HY+15+(-1.5 if f<16 else 0)) if f<30 else nseat_(s,118,-4 if f<32 else -2 if f<34 else 0)
    if not L["light"]: s.tint=(.97,.95,.94)
    if not hit: i=int(t*12)%62 if talk else int((TS-t)*12+.01); mus(s,"valo_pistoleta",1+(i if i<32 else 62-i))
    elif f<2: mus(s,"valo_pistoleta",1)
    else: i=(f-2)//2; L_=F.RECOIL+F.AWAY; mus(s,"issauna",L_[min(i,len(L_)-1)],keep=20000)
    s.tint=None; x,y,k_=LAMP; lampin(s,x,y,k_,L["state"],(y-HOLE)/k_)
    if hit:
        if f<8: hitz2(s,x,y,k_)
        if f<2: s.st(flash(),.20,14,F.flash_mid(),MUX+89,1459)
        v=cl((f/30.-.05)/.38)
        if f>=2: s.pt(lambda c:(c.save(),c.translate(312+26*v,1458+154*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))
        if 2<=f<10:
            r=f//2; s.pt(lambda c:([(c.move_to(HX+a*(46+r*2),HY-58+e*(46+r*2)),c.line_to(HX+a*(58+r*3),HY-58+e*(58+r*3))) for a,e in ((-.95,-.35),(-.72,-.74),(-.30,-1.0),(.35,-1.0))],c.set_source_rgb(1,1,1),c.set_line_width(4),c.stroke()))
        if 4<=f<13: w=(f-4)/9.; s.pt(lambda c:[puff(c,MUX+104+d*10,HOLE-4+e*6-22*w,r*(1-.8*w)) for d,e,r in ((0,0,7.),(1,-.7,5.4),(-1,-.5,4.))])
    bub(s,t,.12,T["me"],"Who stole the bag?",170,520,690,156,78,s.X(287,1412),790); return bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(97,1318),160)
# ---------- 3, 4: with mouths
def key(L,t):
    """(time, values...) keyframes, eased"""
    for a,c in zip(L,L[1:]):
        if t<c[0]: u=es((t-a[0])/(c[0]-a[0])); return [x+(y-x)*u for x,y in zip(a[1:],c[1:])]
    return list(L[-1][1:])
def skinof(p,x0,y0,x1,y1): q=p[y0:y1,x0:x1]; return rgb(np.median((q[...,:3]/np.maximum(q[...,3:],.02)).reshape(-1,3),0))
def vale(t):
    u=t-T["vale"]; m=0 if u<.34 else 1 if u<.74 else 2; vx,up=CX[1]+78,12; o=lev("vale",t) if m<2 else 0
    def f(s):
        p=b.vale_wave() if m==0 else vale_sw(); s.st(p,.34,256,395,vx,b_(2)-14-up); mx,my=F.VM[m>0]; lips(s,vx+(mx-256)*.34,b_(2)-14-up+(my-395)*.34,44*.34,o,skinof(vale_sw(),235,178,275,184)); frontz(s,1,2,b.VDESK); s.pt(MIC)
        if m==1: sx,sy=CX[1]+149,b_(2)-61-up; s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,18,26),(-1.05,20,27),(-2.1,20,27))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=room("B/%d%.1f"%(m,o),1,2,f,off if m==2 else None); return bub(s,u,.05,.74,"No comment.",250,BY_,580,176,92,s.X(vx,b_(2)-80-up),505,"t")
def linemouth(p,x0,y0,x1,y1):
    """where a drawing's straight mouth is"""
    q=p[y0:y1,x0:x1]; ys,xs=np.where((q[...,:3].max(2)<70)&(q[...,3]>.9)); return float(xs.mean()+x0),float(ys.mean()+y0)
F.VM=(linemouth(b.vale_wave(),225,152,285,176),linemouth(vale_sw(),225,152,285,176))
def son(t):
    u=t-T["son"]; m=0 if u<.07 else 1+int((u-.07)/.13)%3; o=lev("son",t); shut=o==0 and .09<u
    def tone(q):
        if m==0: return q
        g1=(1.,.88,.95)[m-1]; x,y=CX[1]+78,b_(1)-38; k=1080/246.; X,Y=(x-CX[1]-WW/2+123)*k,(y-RY[1]+37)*k; yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); r=np.exp(-(((xx-X)/(58*k))**2+((yy-Y)/(66*k))**2))[...,None]; g=q.mean(2,keepdims=True); q=q*.34+g*.66; return q*(np.float32((.20,.13,.10))+r*np.float32((1.52,.92,.40))*g1)+np.float32((16,7,3))*(1-r)
    def f(s):
        s.st(b.boy(),.235,530,720,CX[1]+78,b_(1)+1); X,Y=CX[1]+78+(513-530)*.235,b_(1)+1+(434-720)*.235; sk=skinof(b.boy(),490,462,540,474)
        if shut: s.pt(lambda c:(c.save(),c.translate(X,Y),c.scale(15.5,6.6),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*sk),c.fill(),c.move_to(X-11,Y-2.5),c.curve_to(X-5,Y+3.2,X+5,Y+3.2,X+11,Y-2.5),c.set_source_rgb(*INK),c.set_line_width(1.9),c.stroke()))
    s=room("C/%d%d"%(m,shut),1,1,f,tone); return bub(s,u,.08,2,"I'm asleep.",270,BY_,540,176,92,s.X(CX[1]+80,b_(1)-52),520,"t")
# ---------- 6: Tomas's clip of her: up to her lips, the bang, an empty cup
KP_=.112; PXL,PYT=CX[0]+94-422*KP_,b_(0)-168; RT=.80; OUT=.133; RIM2=(PXL+335*KP_,PYT+478*KP_); AX=RIM2[0]-107.6
UP=(32,34,37,40,42,44,45,46,47,47); DOWN=(80,82,84,86,89,92,95,99)
def pamf(i):
    """a whole frame of the clip, small; the grey patch beside her neck is taken out"""
    k="pamf%d"%i
    if k not in PF:
        p=cv2.imread(NEW+"pam_geria_kadrai/%03d.png"%i,-1).astype(np.float32); c=p[...,:3]; m=np.zeros(p.shape[:2],np.uint8); B_=(slice(470,560),slice(574,662)); m[B_]=((np.ptp(c,axis=2)<30)&(c.max(2)>95)&(c.max(2)<215))[B_]; m=cv2.dilate(m,np.ones((5,5),np.uint8))>0; p[...,3][m&(c.max(2)>75)]=0
        a=p[...,3:]/255; PF[k]=cv2.resize(np.dstack([c*a,a]).astype(np.float32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    return PF[k]
PF={}
def herself(s,i,dx=0,dy=0): st_rot(s,pamf(i),KP_*2,(0,0),PXL+dx,PYT+dy,0); return frontz(s,0,0,b.DESK)
_k=inspect.getsource(NB.hus).replace('clean("cain_12"),1.02,62,0,CX[0]+86','clean("cain_16"),1.02,38,0,CX[0]+70'); _m=dict(NB.__dict__); exec(_k,_m); HUSC=_m["hus"]                  # before the shot he only stands there
F.PLATES["P0"]=caino_yes(lambda:HUSC(HALL-{(1,2),(1,1)},act={(0,0)},dim=STREET,ppl=("otto:228","pat","boy","valesw","caino","suzan","don","robot")))
def sip(t): i=UP[min(int((t-T["sip"])*30+.01)//2,len(UP)-1)]; return still("P0/s%d"%i,lambda s:inroom(s,0,0,lambda s:herself(s,i)),84,160,322)
def dpath(u):
    y=RIM2[1]-4-90*u+611*u*u
    if u<1: return RIM2[0]-AX*(1-(1-u)**4),y
    return float(np.interp(y,[RIM2[1]+517,900,1120,1215,1290,1340,1394],[107.6,84,64,56,78,97,HIT[0]])),y
F.dpath=dpath; HIT2=HIT; _A=90; ULAND=(_A+math.sqrt(_A**2+4*611*(HIT[1]-RIM2[1]+4)))/1222; LAND2=OUT+ULAND*RT
SPL=[(.05,5.2,10,-10),(.09,4.2,-8,12),(.15,5.,2,-6),(.21,3.6,-9,-8),(.28,4.4,6,6),(.36,3.4,-4,0),(.45,3.4,0,0)]
FAN=((198,32,4.4),(184,46,6.),(173,37,4.6),(162,24,3.4),(213,23,3.6),(189,60,3.),(169,55,2.8))
def pam(t):
    u=t-T["pam"]; j=u-OUT; ud=j/RT; pf,jx,jy=(47,0,0) if u<.065 else (47,7,-5) if u<.13 else (47,9,-3) if u<.198 else (DOWN[min(int((u-.198)*30)//2,7)],0,0); e=es((u-.74)/.40); W=322+(200-322)*e; yd=dpath(max(0,ud))[1]; fy=min(max(yd,RIM2[1]),HIT[1]); g1=es((u-.74)/.24); y0=160 if u<.74 else max(160,(1-g1)*160+g1*(fy-W*16/9*.49)); x0=84+(21-84)*e; land=u-LAND2
    if land>=0: W,x0=200,21; y0=HIT[1]-W*16/9*.49
    def win_(s):
        def f(s): herself(s,pf,jx,jy)
        return inroom(s,0,0,f)
    if u<.74: s=still("E/p%d,%d"%(pf,jx),win_,84,160,322)
    elif land<.04:
        s=Shot(plate_("E"),x0,y0,W,sharp=False)
        if y0<405: win_(s)
        if y0+W*16/9>1262: carin(s)
        a=es((y0-160)/700.); s.q=s.q*(1+(np.float32(NIGHT)-1)*a)
    else: s=still("E/end",lambda s:(carin(s),setattr(s,"q",dusk(s.q,NIGHT)),s)[-1],x0,y0,W)
    if y0+W*16/9>1262:
        dip=0 if land<0 else 4.2 if land<.06 else 5. if land<.10 else 2.2 if land<.16 else -1. if land<.22 else 0; n=113 if land<.14 else 502; fg=lambda s:nseat_(s,n,dip*.35); s.tint=FIG; fg(s); bagk(s,"dry" if land<0 else "wet",HX+2,HY+13+dip,fg); s.tint=None
    if 0<=j and land<0:
        q0=s.q.copy()
        def cof(c):
            if j<.10:                                                  # one burst: every lump's ink first, then the coffee over all of it
                L_=[]
                for a,l,r in FAN: l=l*(.55+5*j); q=math.radians(a); L_.append((RIM2[0]+jx+l*math.cos(q),RIM2[1]+jy-l*math.sin(q)+30*j,r*1.1))
                for ink_ in (1,0):
                    for hx,hy,r in L_+[(RIM2[0]+jx-10,RIM2[1]+jy,4.5)]:
                        c.new_path(); c.arc(hx,hy,r+2.4*ink_,0,7); c.set_source_rgb(*(INK if ink_ else N.COFF)); c.fill(); c.move_to(RIM2[0]+jx,RIM2[1]+jy); c.line_to(hx,hy); c.set_line_cap(1); c.set_line_width(r*.9+4.8*ink_); c.stroke()
            for d,r,dx,dy in SPL[::-1]:
                v=ud-d
                if .08<v and j>=.095 and dpath(v)[1]<1235: flyd(c,v,r,1.7,dx,dy,False)
            if j>=.095: flyd(c,ud,11.,2.2)
        s.pt(cof); wx0,wx1=int(s.X(207,0)[0]),int(s.X(CX[0]+5,0)[0])
        if y0<420 and wx1>0: wx0=max(0,wx0); m=np.zeros((1920,1080,1),np.float32); m[:int(max(0,s.X(0,RY[0]+190)[1])),wx0:max(0,wx1)]=1; s.q=s.q*(1-m)+q0*m
    if .065<=u<.198: hx,hy=PXL+47+jx,PYT+34+jy; s.pt(lambda c:([(c.move_to(hx+a*50,hy+e_*50),c.line_to(hx+a*62,hy+e_*62)) for a,e_ in ((-.80,-.72),(-.30,-1.),(.30,-1.),(.80,-.72))],c.set_source_rgb(1,1,1),c.set_line_width(4.5),c.stroke()))
    if land>=0:
        x,y=HIT
        def spl(c):
            if land<.10: r0=10+60*land; c.new_path(); [c.line_to(x+(r0*(1. if i%2==0 else .55))*np.cos(i*np.pi/8),y+(r0*(1. if i%2==0 else .55))*np.sin(i*np.pi/8)) for i in range(16)]; c.close_path(); fill(c,N.COFF,2.2)
            if land<.42:
                for a,v,r in ((-2.7,120,3.4),(-2.2,150,2.6),(-.9,150,2.8),(-.45,130,3.4),(-1.9,90,2.2),(-1.2,100,2.2)): X,Y=x+np.cos(a)*v*(land+.06),y+np.sin(a)*v*(land+.06)+420*land*land; drop(c,X,Y,r,np.arctan2(np.cos(a)*v,-(np.sin(a)*v+840*land))+np.pi,1.5)
        s.pt(spl)
    return s
# ---------- 7: one hand, then both
def lens(t):
    u=t-T["lens"]; s=still("F/l",lambda s:(carin(s),setattr(s,"q",dusk(s.q,NIGHT)),s)[-1],-98,1106,336); rag(s); s.tint=FIG; n=113 if u<.70 else 15 if u<.84 else 506; v=u-.84; hop=0 if n!=506 else -4*math.sin(math.pi*cl(v/.14)) if v<.14 else -3.5*abs(math.sin(math.pi*(v-.36)/.16)) if .36<v<.52 else 0
    f=(lambda s:N.fwave(s,15)) if n==15 else (lambda s:nseat_(s,n,hop)); f(s); bagk(s,"wet",HX-3,HY+17,f); a=eo((u-.14)/.26); nod=-1.5*math.sin(math.pi*cl((u-1.0)/.3)); F.lens205(s,HX-3.3-22*(1-a),HY+3.6-6*(1-a)+nod,.54); s.tint=None
    return bub(s,u,.34,1.90,"Whose is this?",44,250,520,166,76,s.X(HX-89,1390),170)
# ---------- 8: covers her eyes, lets the hand go, points
def suzan(t):
    u=t-T["suz"]; m=0 if u<.46 else 1 if u<.60 else 2 if u<1.20 else 3; k=.1125; o=lev("suzan",t) if m<3 else 0; px_=3.5*(1-eo((u-.60)/.12)) if m==2 else 0; x,y=CX[2]+10+round(px_,1),RY[1]+14; A=(CX[2]+80,RY[1]+17)
    def f(s):
        if m<2: p=clean("suzan_04" if m==0 else "suzan_06"); ax=84 if m==0 else 69; s.st(p,.84,ax,0,*A); mx,my=(92,79) if m==0 else (71,75); lips(s,A[0]+(mx-ax)*.84,A[1]+my*.84,17*.84,o,skinof(p,86,84,94,87) if m==0 else skinof(p,66,79,74,81),0 if m==0 else -.3,(.62,.30))
        else: P=W4.pic("suzan_rodo"); W4.put(s,P,"s",k,0,0,x,y); lips(s,x+776*k,y+523*k,112*k,o,skinof(P,740,560,800,572),.05,(.60,.25))
    s=room("F8/%d%.1f%.1f"%(m,o,px_),2,1,f,off if m==3 else None); return bub(s,u,.12,1.18,"Ask him.",400,BY_,430,176,96,s.X(CX[2]+92,RY[1]+92) if m<2 else s.X(x+770*k,y+566*k),600,"t")
# ---------- 9
def cain(t):
    u=t-T["cain"]; JU=.44; j=u-JU; up=0. if u>.20 else 40*(1-eo(u/.20)); air=0<=j<.46 or .46<=j<.64; h=(1-((j-.23)/.23)**2)*14 if 0<=j<.46 else (1-((j-.55)/.09)**2)*3.5 if .46<=j<.64 else 0; dark=u>1.20; o=lev("cain",t); shut=o==0 and u>.20
    bald,wig,wo=b.rgba(CG+"hug_bald.png").copy(),b.rgba(CG+"wig_front.png"),b.rgba(CG+"hug_wig_on.png").copy(); bald[1500:]=0; wo[1500:]=0; sk=skinof(bald,640,1014,790,1024)
    def f(s):
        F.yes_things(s); kk=.074; X,Y=CX[0]+86-SHX,RY[1]+92+up; s.st(bald if air else wo,kk,655,1160,X,Y); mx,my=X+(714-655)*kk,Y+(976-1160)*kk
        if shut: s.pt(lambda c:(c.rectangle(mx-9,my-3.6,18,7.2),c.set_source_rgb(*sk),c.fill(),c.move_to(mx-7.6,my),c.line_to(mx+7.6,my),c.set_source_rgb(*INK),c.set_line_width(1.5),c.stroke()))
        frontz(s,0,1,CHAIR)
        if air: s.st(wig,kk,790,560,X+4-h*.55,RY[1]+46-h*1.22,-8*min(1,h/8))
        if 0<=j<.42: s.pt(lambda c:([(c.move_to(X+a,RY[1]+b0),c.line_to(X+a+d,RY[1]+b0+e)) for a,b0,d,e in ((-48,46,-9,4),(-52,32,-9,-2),(-46,18,-7,-6))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=room("G9/%.2f%.1f%d%d%d"%(h,up,dark,0<=j<.42,shut),0,1,f,off if dark else None); return bub(s,u,.28,1.20,"Not mine!",250,BY_,580,190,112,s.X(CX[0]+86-SHX,RY[1]+84),520,"t")
# ---------- the bag over his head, in any state
PAD=60
@b.once
def liftbase():
    """nauji/krepsys_virs_galvos.py, its figure and its front hand, read only"""
    src=open(NEW+"krepsys_virs_galvos.py").read().split("def make(")[0].replace('"filipe_kelia_krepsi.png"','NEW+"filipe_kelia_krepsi.png"').replace('cv2.imwrite("/tmp/keep.png"','(lambda *a:0)("x"'); ns=dict(NEW=NEW); import contextlib,io
    with contextlib.redirect_stdout(io.StringIO()): exec(src,ns)
    return ns
BAGP=dict(width=680,cx=415,bottom=444,tilt=2.0)
@b.once
def liftpic(state,peel=None):
    """the same whole drawing, his own fingers over our bag; its light rim as everywhere"""
    ns=liftbase(); H,W=ns["H"],ns["W"]; k=D2.bag(3,state,peel); ys,xs=np.where(k[...,3]>.08); x0,y0=xs.min(),ys.min(); k=k[y0:ys.max()+1,x0:xs.max()+1]; s=BAGP["width"]/k.shape[1]; k=cv2.resize(k,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=k.shape[:2]
    M=cv2.getRotationMatrix2D((w/2,h),-BAGP["tilt"],1); M[:,2]+=(BAGP["cx"]-w/2,BAGP["bottom"]+PAD-h); L=cv2.warpAffine(k,M,(W,H+PAD),flags=cv2.INTER_CUBIC).clip(0,255); L[...,3]=L[...,3].clip(0,1); L[...,:3]=np.minimum(L[...,:3],L[...,3:]*255)
    pad=lambda q:(lambda a:np.dstack([a[...,:3]*a[...,3:]/255,a[...,3:]/255]))(np.vstack([np.zeros((PAD,W,4),np.float32),q.astype(np.float32)])); over=lambda A,B_:A*(1-B_[...,3:])+B_
    a=cv2.GaussianBlur(cv2.dilate((L[...,3]>.5).astype(np.float32),el(15)),(0,0),2)[...,None]; a[520:]=0; R=over(over(np.dstack([RIMC*a,a]),over(pad(ns["fig"]),L)),pad(ns["left"])); q=M@np.float32([(600*3-x0)*s,(D2.SY*3-y0)*s,1]); return R.astype(np.float32),(float(q[0]),float(q[1]),3*s)
def lift2(s,rot=0,dx=0,dy=0,state="wet",peel=None):
    """he sits; rot turns the whole drawing about the place he sits on"""
    x,y=HX+4,HY+15; s.pt(lambda c:(c.save(),c.translate(x-6,y+1),c.scale(36,5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.05,.10,.45),c.fill())); P,_=liftpic(state,peel); z=min(1.,KF*s.k); P=P if z==1 else cv2.resize(P,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); return s.st(P,KF/z,SEAT[0]*z,SEAT[1]*z,x+dx,y+dy,rot)
# ---------- 10: he runs down; the dentist's window
CAP_=dict(A=("cain_siekia_A",.150,(660,428)),s14=("cain_s14",.375,(300,158)),s15=("cain_s15",.375,(300,157)),s16=("cain_s16",.375,(290,173)))      # drawing, scale, the underside of the fist that holds the ledge
def out5(s,n,fx,th,dy=0,fig=(.98,.95,.93),dark=(.80,.76,.74)):
    """Cain, one whole drawing, turned about the fist that grips the dentist's ledge; what is behind the glass is in the lit room"""
    f_,k,a=CAP_[n]; z0=s.q.copy(); y=SL(4)+3+dy; s.tint=fig; st_rot(s,pic(f_),k,a,fx,y,th); A=s.q; s.q=z0.copy(); s.tint=dark; st_rot(s,pic(f_),k,a,fx,y,th); s.tint=None
    f=CX[0]+4.4; X=lambda v:int(np.clip(s.X(v,0)[0],0,1080)); Y=lambda v:int(np.clip(s.X(0,v)[1],0,1920)); A[:,X(f):]=s.q[:,X(f):]; A[Y(b_(4)-3):,X(f):]=z0[Y(b_(4)-3):,X(f):]; A[Y(SL(4)+3.5):,X(fx-34):X(f)]=z0[Y(SL(4)+3.5):,X(fx-34):X(f)]; s.q=A
    return s.pt(lambda c:(c.move_to(f,RY[4]+4),c.line_to(f,b_(4)-4),c.set_source_rgb(.050,.040,.075),c.set_line_width(4.2),c.stroke()))
def street0(s): carin(s); s.q=dusk(s.q,(.80,.75,.73)); return s
def litstreet(s): s.q=s.q*1.; return street0(s)
RUN=[("R0",0,0),("R2",2,8),("R0",8,9),("R3",9,15),("R0",15,16),("R4",16,99)]
def run(t):
    """close: his light goes down the stairs with him, six frames a floor; then he is out over the car"""
    f=int(round((t-T["run"])*30)); k=[q for q in RUN if f>=q[1]][-1]; s=still(k[0]+"/r",street0,-28,626,440)
    if k[0] in ("R2","R3"):
        j=int(k[0][1]); i=(f-k[1])//2; keep=s.q.copy(); m=glassmask(s,0,j); s.tint=(.94,.94,.94); x=CX[0]+(128-43*i if j==3 else 42+43*i); p=clean("cain_06" if j==3 else "cain_07"); s.st(p,.745,p.shape[1]/2,p.shape[0],x,b_(j)-8+(-5 if i%2 else 0),(4 if i%2 else -2)*(1 if j==3 else -1)); s.tint=None; s.q=keep*(1-m)+s.q*m
    s.tint=MOON; lift2(s,0 if f<16 else -2); s.tint=None
    if f>=19: n,fx,th=at([(0,"A",236,-52),(2,"A",214,-46),(4,"A",203,-41),(8,"A",206,-43)],f-19)[1:]; out5(s,n,fx,th)
    return s
# three near misses, each one further out: s, drawing, fist, turn | the thief: turn
TEASE=[(0.,"A",206,-44,-1),(.14,"A",203,-42,-1),(.24,"A",202,-41.5,-1),(.34,"A",203,-42,5),(.46,"A",206,-46,8),(.58,"A",206,-46,2),(.66,"s14",203,-44,0),(.74,"s14",200,-38,0),(.82,"s14",199,-37,0),(.92,"s14",201,-40,-5),(1.02,"s14",203,-44,0),(1.12,"s15",194,-41,15),(1.20,"s15",187,-36.5,18),(1.30,"s16",186,-41,18),(1.40,"s15",187,-36.5,17),(1.50,"s16",186,-41,18),(1.60,"s15",187,-36.5,17)]
def tease(u):
    """the drawing of the moment; place and turn run on between two moments with the same drawing"""
    for a,c in zip(TEASE,TEASE[1:]):
        if u<c[0]: e=es((u-a[0])/(c[0]-a[0])); g1=e if a[1]==c[1] else 0; return a[1],a[2]+(c[2]-a[2])*g1,a[3]+(c[3]-a[3])*g1,a[4]+(c[4]-a[4])*e
    return TEASE[-1][1:]
LOW=lambda r: .7*max(0,r-10)                                 # leaning far over, he sinks a little into the dent
def reach(t):
    u=t-T["reach"]; n,fx,th,r=tease(u); s=still("R4/c",street0,-22,1028,318); s.tint=MOON; lift2(s,r,0,LOW(r)); s.tint=None; out5(s,n,fx,th); return s
def hole(t):
    """he has found the hole he made himself; behind his back the two go on"""
    u=t-T["hole"]; s=still("R4d/h",street0,18,962,408); rag(s); i=int(u/.10); n="s15" if i%2 else "s16"; r=key([(0.,17),(.34,17),(.44,15),(.60,15),(.70,18),(1.,18)],u)[0]; s.tint=MOON; lift2(s,r,0,LOW(r)); s.tint=None; out5(s,n,187,-36.5 if i%2 else -41)
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; a=eo((u-.04)/.20); F.lens205(s,x-1-14*(1-a)+1.6*math.sin(math.pi*cl((u-.5)/.3)),HOLE-5*(1-a),.60,1.9); s.tint=None; return s
# ---------- 11: the same picture, close: the sticker falls past his happy face
LV=(HX+4-51,1207.,102.)
def liveshot(key_,state,peel,x0,y0,W):
    def mk(s): s.q=cv2.GaussianBlur(s.q,(0,0),11); [s.st(N.sub(carp(n),300,440,680,860),.40,958-300,1010-440,X0,Y0) for n in ("back","dent")]; s.q=dusk(s.q,(.74,.68,.66)); s.tint=(.99,.97,.96); lift2(s,0,0,0,state,peel); s.tint=None; return s
    return still("R0/"+key_,mk,x0,y0,W)
def badge(): _,(x,y,z)=liftpic("gone",None); return HX+4+(x-SEAT[0])*KF,HY+15+(y-SEAT[1])*KF,z*KF
def lion(t):
    f=int(round((t-T["lion"])*30)); st=("wet",None) if f<6 else ("lift",.07 if f<8 else .15) if f<10 else ("half",.30 if f<13 else .47) if f<16 else ("gone",None); s=liveshot("v%s%s"%st,*st,*LV)
    if f>=16:
        v=(f-16)/30.
        if v<.75: bx,by,z=badge(); P=D2.sticker(z*s.k,wet=True); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,bx+2+34*v+5*math.sin(v*11),by+1.5+22*v+330*v*v,-10-230*v)
    live(s)
    if f%30>=18: s.q=_pt(s.q,lambda c:(c.arc(139,292,15.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    return s
def tvp(near,w,h):
    W,x0,y0=(LV[2]+16,LV[0]-8,1228.) if not near else (80.,HX+5-40,1232.); q=liveshot("tv%d"%near,"gone",None,x0,y0,W).q.copy(); hh=int(1080*h/w); c=q[:hh].copy(); z=1080/w; return _pt(c,lambda c_:(c_.rectangle(20*z,(18 if near else 18)*z,104*z,40*z),fill(c_,(.88,.12,.14)),c_.arc(39*z,38*z,6.5*z,0,7),fill(c_,(1,1,1)),c_.select_font_face("Lilita One"),c_.set_font_size(27*z),c_.move_to(53*z,47.5*z),c_.set_source_rgb(1,1,1),c_.show_text("LIVE")),1)
F.tvp=tvp
# ---------- 12: he puts the cards down, looks at the picture, at his wall, and opens
_s=inspect.getsource(F.clubroom).replace("def clubroom(deg,card,near)","def clubroom(deg,card,near,turn=0)").replace("800,812,z=1)","800,812,z=1) if not turn else _st(im,p,1.,p.shape[1]/2,ys+560,800-6*turn,812+560,-turn,z=1)").replace("if card==4]","if card in (4,'side')]"); exec(_s,F.__dict__); clubroom=F.clubroom
def club(t):
    u=t-T["club"]; card,turn=at([(0,1,0),(.34,2,0),(.48,3,0),(.62,4,0),(.94,"side",0),(1.50,"side",3),(1.57,"side",6),(1.98,4,0)],u)[1:]; fl=2.14; deg=180-30*int(cl((u-fl)/.40)*6.001) if u<fl+.44 else 30 if u<fl+.505 else 0; near=u>=1.06
    s=on(BG(("club",deg,card,near,turn),lambda:clubroom(deg,card,near,turn)),0,0,1080)
    if int(round(u*30))%30>=18: s.q=_pt(s.q,lambda c:(c.arc(30+26+39,840+26+38,7.6,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    if card==4:
        from sheets import cell
        p=cell("dad16",4); x0,y0,x1,y1=b.box(p); mx,my=F.DM; X,Y=752+(mx-(x0+x1)/2)*1.5,1496+(my-y1)*1.5; lips(s,X,Y,52*1.5,lev("open",t),skinof(p,290,246,320,252),0,(.60,.13))
        if 3.10<u<3.20 or .74<u<.82: blink(s,p,(x0+x1)/2,y1)
    return bub(s,u,2.58,9,"We're open.",486,560,450,150,80,(611,988),535)
sys.path.insert(0,"/home/claude/ag/heist/club"); from sheets import cell as _cell; F.DM=linemouth(_cell("dad16",4),276,222,336,246)
def blink(s,p,cx,y1):
    sk=skinof(p,290,200,320,212)
    for ex in (262,354): s.pt(lambda c:(c.save(),c.translate(752+(ex-cx)*1.5,1496+(182-y1)*1.5),c.scale(33,19),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*sk),c.fill(),c.move_to(752+(ex-cx)*1.5-31,1496+(184-y1)*1.5),c.line_to(752+(ex-cx)*1.5+31,1496+(184-y1)*1.5),c.set_source_rgb(*INK),c.set_line_width(6),c.stroke()))
FN=F.FN; FN.clear(); FN.update(ask=street,me=street,vale=vale,son=son,sip=sip,shot=street,pam=pam,lens=lens,suz=suzan,cain=cain,run=run,reach=reach,hole=hole,lion=lion,club=club)
frame=F.frame; FALL=(int((T["pam"]+.76)*30),int((T["pam"]+LAND2)*30)+1)
ST={"1":.5,"2":2.0,"3":2.9,"4":4.0,"5a":4.7,"5b":4.91,"5c":5.5,"6a":6.2,"6b":6.66,"6c":7.5,"7":8.9,"8a":9.7,"8b":9.96,"8c":10.44,"9":11.46,"10a":12.30,"10b":12.52,"10c":13.38,"10d":13.94,"10e":14.46,"10f":15.0,"11":17.1,"12a":18.7,"12b":20.5}
CP2={"1":("0,0","„Who stole the bag?“","Kaip antrame juodraštyje."),"2":("1,4","„Me.“","Niekas neatsisuka."),"3":("2,4","„No comment.“","Trumpiau."),"4":("3,2","„I'm asleep.“","Trumpiau."),"5a":("4,2","PAGALIAU","Puodelis prie lūpų (Tomo klipas)."),"5b":("4,9","ŠŪVIS","Tuo pačiu metu apačioje."),"5c":("5,4","ATSIGRĘŽIA","Nauja poza, išsigandęs."),"6a":("6,1","TAS PATS ŠŪVIS","Kava išsprūsta pro langą."),"6b":("6,3","TUŠČIA","Tas pats veidas, lėtai mirkteli."),"6c":("7,3","PATAIKO","Krepšys įdumba."),"7":("7,8","„Whose is this?“","Viena ranka, tada abi."),"8a":("9,5","„Ask…","Užsidengia akis."),"8b":("9,9","TARPINĖ","Užverčia akis."),"8c":("10,1","…him.“","Parodo į Cainą."),"9":("10,8","„Not mine!“","Perukas pašoka."),"10a":("12,2","BĖGA","Kamera arčiau, 6 kadrai aukštui."),"10b":("12,4","ŽEMIAU","Antras aukštas."),"10c":("13,1","1 KARTAS","Beveik paliečia rankeną."),"10d":("13,8","2 KARTAS","Išlenda toliau."),"10e":("14,3","3 KARTAS","Kojos ore, krepšys žemyn į kairę."),"10f":("14,7","SKYLĖ","Tyrėjas to nemato."),"11":("15,7","LIŪTAS","Šypsena ta pati."),"12a":("18,5","PAŽIŪRI","Kortos jau padėtos."),"12b":("20,2","„We're open.“","Nesišypso.")}
if __name__=="__main__":
    if AF[0]=="lapas": import inspect; V.ME6,V.CAP=ME8,CP2; exec(inspect.getsource(V.sheet).replace("kadrai v3","kadrai v7 (iš filmo)").replace("21,5 s","21,5 s"),V.__dict__); V.sheet(name="Not_Mine_kadrai_v7.png"); sys.exit()
    if AF[0]=="kadrai": [cv2.imwrite(ME8+"st/%s.png"%k,frame(int(round(x*FPS)))) for k,x in ST.items() if len(AF)<2 or k in AF[1:]]; sys.exit()
    if AF[0].endswith(".png"):
        L=[]; w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8"))
        for x in AF[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(AF[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)])); sys.exit()
    a,z=(int(x) for x in AF[1].split("-")); oh=OWD*16//9; t0=time.time(); import resource
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",AF[0]],stdin=subprocess.PIPE); last=None; CUT=[int(math.ceil(v*FPS-.01)) for v in T.values()]
    for f in range(a,z):
        c0=max([q for q in CUT if q<=f]); q=f if FALL[0]<=f<FALL[1] else c0+(f-c0)//2*2                 # the falling drop on ones: two frames are a whole floor
        if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait(); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
