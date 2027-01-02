"""Not Mine (money heist 5), the moving draft.   . /tmp/cv/env.sh; OW=540 python3 nm_film.py OUT.mkv a-b | python3 nm_film.py SHEET.png t,t,t | python3 nm_film.py kadrai
   Everything is drawn by the code of the accepted stills (../v2 ../v3 ../v4); figures are whole library drawings, a new picture every second frame."""
import sys,os,math,subprocess,time; ME8="/home/claude/ag/heist/serijos/s5/v5/"; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v4"); AF=sys.argv[1:]; sys.argv=["x"]
import nm_v4 as W4; from nm_v4 import *; import nm_v3 as V; from nm_v3 import nseat,cellz,bagk,yes_things,beam,rag,over_sill,plaque
_st,_pt=NB._st,NB._pt; FPS=30; OWD=int(os.environ.get("OW","540"))
cl=lambda u:min(max(u,0.),1.); es=lambda u:cl(u)**2*(3-2*cl(u)); eo=lambda u:1-(1-cl(u))**3
def at(L,t):
    v=L[0]
    for q in L:
        if t>=q[0]-1e-6: v=q
    return v
# the poster hangs where Going Down v4 has it, on the right of his wall
_y=inspect.getsource(V.yes_things).replace("x,y=CX[0]+13,RY[1]+17","x,y=CX[0]+120,RY[1]+13"); exec(_y,V.__dict__); yes_things=V.yes_things; SHX=12                             # he stands 12 to the left, clear of it
_h=inspect.getsource(NB.hus); assert _h.count('clean("cain_12"),1.02,62,0,CX[0]+86')==1; _n=dict(NB.__dict__); exec(_h.replace('clean("cain_12"),1.02,62,0,CX[0]+86','clean("cain_12"),1.02,62,0,CX[0]+86-SHX').replace("-SHX","-12"),_n); hus=_n["hus"]
# ---------- times: where each picture starts, seconds
T=dict(ask=0.,me=1.40,vale=2.60,son=3.56,shot=4.72,pam=6.24,lens=7.84,suz=9.70,cain=11.00,reach=12.86,hole=14.10,lion=15.22,club=17.06,end=20.90); TS=4.96       # TS: the shot
SC=[k for k in T if k!="end"]
BGC={}
def BG(k,f,n=16):
    if k not in BGC:
        while len(BGC)>=n: BGC.pop(next(iter(BGC)))
        BGC[k]=f().clip(0,255).astype(np.uint8)
    return BGC[k].astype(np.float32)
def on(q,x0,y0,W): s=Shot.__new__(Shot); s.x0,s.y0,s.k,s.tint,s.q=x0,y0,1080/W,None,q; return s
def still(key,make,x0,y0,W):
    """a standing camera's ground, drawn once"""
    return on(BG(key,lambda:make(Shot(plate_(key),x0,y0,W)).q),x0,y0,W)
ALLP=("pat","boy","valesw","caino","suzan","don","robot")
EMPTY={(1,2),(1,1),(0,3),(1,3),(2,3),(0,2),(2,2),(2,4),"lift"}
def caino_yes(f):
    def g_(): V.house(True); q=f(); V.house(False); return q
    return g_
PLATES=dict(A=lambda:hus(HALL,dim=STREET),A2=lambda:hus(HALL,dim=STREET,ppl=("otto:225","pam:8")+ALLP),D=lambda:hus(HALL-EMPTY,dim=STREET,ppl=("otto:225","pam:8")+ALLP),
    B=lambda:hus(HALL-{(1,2)},dim=STREET,ppl=("otto:228","pat","boy","caino","suzan","don","robot","pam:8")),C=lambda:hus(HALL-{(1,2),(1,1)},dim=STREET,ppl=("otto:228","pat","valesw","caino","suzan","don","robot","pam:8")),
    E=caino_yes(lambda:hus({(0,0),(0,1),(2,1)},act={(0,0)},ppl=("otto:225",)+ALLP)),F=lambda:hus({(0,0),(0,1),(2,1)},ppl=("otto:225","pam:16")+ALLP),
    F8=lambda:hus({(0,1),(2,1)},ppl=("otto:225","pat","boy","valesw","don","robot","pam:16")),G9=lambda:hus({(0,1)},act={(0,1)},ppl=("otto:225","pat","boy","valesw","don","robot","pam:16")),H=NIGHT_)
def plate_(k): return plate(k.split("/")[0],PLATES[k.split("/")[0]])
def bub(s,t,a,z,*q,**k): return say(s,*q,**k) if a<=t<z else s
# ---------- Mr. Mustard out of the clips, small and kept
MK={}
def mus(s,name,n,h=232,keep=None):
    """a whole frame of the clip; his feet stay where the clip has them"""
    fx,fy=(907.5,1036.) if name=="valo_pistoleta" else (618.5,1041.)
    if (name,n) not in MK: p=key_cream(clip_frame(name,n),keep); MK[name,n]=cv2.resize(p,None,fx=.625,fy=.625,interpolation=cv2.INTER_AREA).astype(np.float16)
    s.pt(lambda c:(c.save(),c.translate(MUX+2,1587),c.scale(h*.33,h*.035),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); return s.st(MK[name,n].astype(np.float32),h/955/.625,fx*.625,fy*.625,MUX,1590)
@b.once
def flash():
    """the muzzle flash of his own clip, whole"""
    p=key_cream(clip_frame("issauna",21),300).copy(); p[:,:1186]=0; ys,xs=np.where(p[...,3]>.5); return p[ys.min()-3:ys.max()+4,1186:xs.max()+4]
@b.once
def flash_mid(): q=flash(); r=q[:,2:12,3].max(1); w=np.where(r>.5)[0]; return float(w.mean())           # where it leaves the barrel
def eyes(s):
    """film 4's alarm: her headlights"""
    return s.pt(lambda c:[(c.move_to(62,1386),c.line_to(-60,1352),c.line_to(-60,1432),c.line_to(62,1397),c.close_path(),c.set_source_rgba(1,.93,.55,.38),c.fill()),(c.save(),c.translate(68,1391),c.rotate(-.22),c.scale(17,5.5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,.95,.62),c.fill())])
def wave(s,n): f0=lambda s:N.fwave(s,n); f0(s); return bagk(s,"dry",HX+2,HY+12,f0)
RECOIL=(22,23,24,24,25,26,27,28,29,29); AWAY=(14,12,11,10,9,8,6,4,2,1)           # Tomas's clip on; then its beginning backwards: the pistol goes home
def street(t):
    f=int(round((t-TS)*30)); L=D2.lamp_state(f) if f>=0 else dict(state="ON",light=True,sparks=False); hit=f>=0
    def mk(s):
        if L["light"]: glow(s)
        carin(s)
        if not L["light"]: s.q=dusk(s.q,NIGHT)
        return s
    k=("A2" if hit else "A") if L["light"] else "D"; s=still(k+"/st",mk,MX0,MY0,MW)
    if not hit and int(t/.24)%2==0: eyes(s)
    if not L["light"]: s.tint=FIG
    if t<T["me"] or t>T["vale"] and not hit: nseat(s,118)
    elif not hit: wave(s,16 if t<T["me"]+.10 else 15)
    else: nseat(s,507)
    if not L["light"]: s.tint=(.97,.95,.94)
    u=t-TS
    if not hit: i=int(t*12)%62 if t<T["shot"] else int((TS-t)*12+.01); mus(s,"valo_pistoleta",1+(i if i<32 else 62-i))
    elif f<2: mus(s,"valo_pistoleta",1)
    else:
        i=(f-2)//2; mus(s,"issauna",(RECOIL+AWAY)[min(i,len(RECOIL+AWAY)-1)],keep=20000)
    s.tint=None; x,y,k_=LAMP; lampin(s,x,y,k_,L["state"],(y-HOLE)/k_)
    if hit:
        if f<2: s.st(flash(),.20,14,flash_mid(),MUX+89,1459)
        if 2<=f<8: hitz(s,x,y,k_)
        v=cl((u-.05)/.38)
        if f>=2: s.pt(lambda c:(c.save(),c.translate(312+26*v,1458+154*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))
        if 4<=f<13: w=(f-4)/9.; s.pt(lambda c:[puff(c,MUX+104+d*10,HOLE-4+e*6-22*w,r*(1-.8*w)) for d,e,r in ((0,0,7.),(1,-.7,5.4),(-1,-.5,4.))])
    bub(s,t,.12,T["me"],"Who stole the bag?",196,640,676,156,76,s.X(287,1412),690); return bub(s,t,T["me"]+.14,T["vale"],"Me.",44,640,250,160,96,s.X(97,1322),158)
# ---------- the windows
def off(q): a=q.mean(2,keepdims=True); return SHADE*.80+(a*.6+q*.4)*.10
def room(key,i,j,f,tone=None):
    def mk(s): inroom(s,i,j,f,tone=tone); return s
    x0,y0,W=CX[i]+WW/2-123,RY[j]-37,246; return still(key,mk,x0,y0,W)
def vale(t):
    u=t-T["vale"]; m=0 if u<.34 else 1 if u<.80 else 2; vx,up=CX[1]+78,12
    def f(s):
        if m==0: s.st(b.vale_wave(),.34,256,395,vx,b_(2)-14-up)
        else: s.st(vale_sw(),.34,256,395,vx,b_(2)-14-up)
        frontz(s,1,2,b.VDESK); s.pt(MIC)
        if m==1: sx,sy=CX[1]+149,b_(2)-61-up; s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,18,26),(-1.05,20,27),(-2.1,20,27))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=room("B/%d"%m,1,2,f,off if m==2 else None); return bub(s,u,.06,.78,"No comment.",250,BY_,580,176,92,s.X(vx,b_(2)-80-up),505,"t")
def son(t):
    u=t-T["son"]; m=0 if u<.22 else 1+int((u-.22)/.13)%3
    def tone(q):
        if m==0: return q
        g1=(1.,.88,.95)[m-1]; x,y=CX[1]+78,b_(1)-38; k=1080/246.; X,Y=(x-CX[1]-WW/2+123)*k,(y-RY[1]+37)*k; yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); r=np.exp(-(((xx-X)/(58*k))**2+((yy-Y)/(66*k))**2))[...,None]; g=q.mean(2,keepdims=True); q=q*.34+g*.66; return q*(np.float32((.20,.13,.10))+r*np.float32((1.52,.92,.40))*g1)+np.float32((16,7,3))*(1-r)
    s=room("C/%d"%m,1,1,lambda s:s.st(b.boy(),.235,530,720,CX[1]+78,b_(1)+1),tone); return bub(s,u,.36,2,"I'm asleep.",270,BY_,540,176,92,s.X(CX[1]+80,b_(1)-52),520,"t")
def suzan(t):
    u=t-T["suz"]; m=0 if u<.62 else 1 if u<1.22 else 2; k=.1125; x,y=CX[2]+10,RY[1]+14
    f=(lambda s:s.st(clean("suzan_04"),.84,84,0,CX[2]+80,RY[1]+17)) if m==0 else (lambda s:W4.put(s,W4.pic("suzan_rodo"),"s",k,0,0,x,y))
    s=room("F8/%d"%m,2,1,f,off if m==2 else None); return bub(s,u,.20,1.20,"Ask him.",400,BY_,430,176,96,s.X(CX[2]+92,RY[1]+92) if m==0 else s.X(x+770*k,y+566*k),600,"t")
def cain(t):
    """he comes up behind his armchair, lies, the wig jumps, he puts out the light"""
    u=t-T["cain"]; JU=.56; j=u-JU; up=0. if u>.24 else 40*(1-eo(u/.24)); air=0<=j<.56 or .56<=j<.80; h=(1-((j-.28)/.28)**2)*14 if 0<=j<.56 else (1-((j-.68)/.12)**2)*3.5 if .56<=j<.80 else 0; dark=u>1.66
    bald,wig,wo=b.rgba(CG+"hug_bald.png").copy(),b.rgba(CG+"wig_front.png"),b.rgba(CG+"hug_wig_on.png").copy(); bald[1500:]=0; wo[1500:]=0
    def f(s):
        V.yes_things(s); kk=.074; X,Y=CX[0]+86-SHX,RY[1]+92+up; s.st(bald if air else wo,kk,655,1160,X,Y); frontz(s,0,1,CHAIR)
        if air: s.st(wig,kk,790,560,X+4-h*.55,RY[1]+46-h*1.22,-8*min(1,h/8))
        if 0<=j<.5: s.pt(lambda c:([(c.move_to(X+a,RY[1]+b0),c.line_to(X+a+d,RY[1]+b0+e)) for a,b0,d,e in ((-48,46,-9,4),(-52,32,-9,-2),(-46,18,-7,-6))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=room("G9/%.2f%.1f%d%d"%(h,up,dark,0<=j<.5),0,1,f,off if dark else None); return bub(s,u,.44,1.64,"Not mine!",250,BY_,580,190,112,s.X(CX[0]+86-SHX,RY[1]+84),520,"t")
# ---------- Pam's coffee and the one drop
JERK=.12; RT=.62; LAND=JERK+1.5625*RT; PXP,DYP=CX[0]+99,b_(0)-30; RIM=(PXP+14.6,DYP-51.6); HIT=(HX+2,HY-.5)
def dpath(u):
    y=RIM[1]-5-240*u+611*u*u
    if u<1: return RIM[0]-234*(1-(1-u)**2),y
    return float(np.interp(y,[650,900,1120,1215,1290,1340,1396],[107.6,84,64,56,78,97,HIT[0]])),y
def flyd(c,u,r,st=2.1,dx=0,dy=0,shine=True):
    (x,y),(x1,y1),(x2,y2)=dpath(u),dpath(max(0,u-.01)),dpath(u+.01); q=np.arctan2(x1-x2,-(y1-y2)); drop(c,x+dx,y+dy,r,q,st)
    if shine and r>5.5: c.save(); c.translate(x+dx,y+dy); c.rotate(q); c.move_to(-r*.40,-r*.9); c.curve_to(-r*.62,-r*.3,-r*.66,r*.2,-r*.42,r*.62); c.restore(); c.set_source_rgb(*N.COFH); c.set_line_width(2.3); c.stroke()
DR=[(0.,10.,2.3,0,0)]+[(d,r,1.9,dx,dy) for d,r,dx,dy in ((.10,8.6,3,-4),(.20,9.6,-5,6),(.30,7.4,4,0),(.42,6.4,-3,0),(.55,5.4,2,0),(.07,4.,10,-15),(.15,3.8,-9,18),(.26,4.2,10,-10),(.37,3.6,-10,12),(.48,3.8,8,0),(.62,3.6,0,0))]
def pam(t):
    u=t-T["pam"]; j=u-JERK; ud=j/RT; yd=dpath(max(0,ud))[1]; e=es((u-.52)/.50); W=322+(200-322)*e; y0=160+(1222-160)*0 ; fy=min(max(yd,RIM[1]),HIT[1]); y0=160 if u<.50 else max(160,(1-es((u-.50)/.25))*160+es((u-.50)/.25)*(fy-W*16/9*.49)); x0=84+(21-84)*e; land=u-LAND
    if land>=0: W,x0=200,21; y0=HIT[1]-W*16/9*.49
    def win_(s):
        def f(s): s.st(clean("pam_08"),.56,75,clean("pam_08").shape[0],PXP,DYP,-9 if j>=0 else 0); frontz(s,0,0,b.DESK)
        return inroom(s,0,0,f)
    if u<.50: s=still("E/p%d"%(j>=0),win_,84,160,322)
    elif land<0 or land<.04:
        s=Shot(plate_("E"),x0,y0,W,sharp=False)
        if y0<405: win_(s)
        if y0+W*16/9>1262: carin(s)
        a=es((y0-160)/700.); s.q=s.q*(1+(np.float32(NIGHT)-1)*a)
    else: s=still("E/end",lambda s:(carin(s),setattr(s,"q",dusk(s.q,NIGHT)),s)[-1],x0,y0,W)
    if y0+W*16/9>1262:
        fg=lambda s:nseat(s,113); s.tint=FIG; fg(s); bagk(s,"dry" if land<.0 else "wet",HX+2,HY+13,fg); s.tint=None
    if 0<=j<LAND-JERK:
        q0=s.q.copy()
        def cof(c):
            if ud<.22: tx,ty=RIM[0]+1,RIM[1]+1; hx,hy=dpath(max(ud,.10)); r=9.4; q=np.arctan2(tx-hx,-(ty-hy)); drop(c,hx,hy,r,q,max(1.4,np.hypot(tx-hx,ty-hy)/r/1.5))
            for d,r,st,dx,dy in DR[::-1]:
                v=ud-d
                if .12<v and (not d or dpath(v)[1]<1235): flyd(c,v,r if d else r,st,dx,dy)
        s.pt(cof); wx0,wx1=int(s.X(207,0)[0]),int(s.X(CX[0]+5,0)[0])
        if y0<420 and wx1>0: wx0=max(0,wx0); m=np.zeros((1920,1080,1),np.float32); m[:int(max(0,s.X(0,RY[0]+190)[1])),wx0:max(0,wx1)]=1; s.q=s.q*(1-m)+q0*m
    if j>=0 and u<.50: hx,hy=PXP+15,DYP-95; s.pt(lambda c:([(c.move_to(hx+a*46,hy+e_*46),c.line_to(hx+a*57,hy+e_*57)) for a,e_ in ((-.99,-.14),(-.90,-.50),(-.66,-.82))],c.set_source_rgb(1,1,1),c.set_line_width(4.5),c.stroke()))
    if land>=0:
        x,y=HIT
        def spl(c):
            if land<.10: r0=10+60*land; [c.new_path() for _ in (0,)]; [c.line_to(x+(r0*(1. if i%2==0 else .55))*np.cos(i*np.pi/8),y+(r0*(1. if i%2==0 else .55))*np.sin(i*np.pi/8)) for i in range(16)]; c.close_path(); fill(c,N.COFF,2.2)
            if land<.42:
                for a,v,r in ((-2.7,120,3.4),(-2.2,150,2.6),(-.9,150,2.8),(-.45,130,3.4),(-1.9,90,2.2),(-1.2,100,2.2)): X,Y=x+np.cos(a)*v*(land+.06),y+np.sin(a)*v*(land+.06)+420*land*land; drop(c,X,Y,r,np.arctan2(np.cos(a)*v,-(np.sin(a)*v+840*land))+np.pi,1.5)
        s.pt(spl)
    return s
# ---------- 7: the lens lies on the sticker; 10b: on the hole
def lens205(s,lx,ly,k,Z_=1.42):
    """Mr. Mustard (fk_205, whole); what his glass covers is what we see in it, larger"""
    was=s.q.copy(); s.pt(lambda c:(c.save(),c.translate(lx-150*k,ly+232*k),c.scale(92*k,9*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); cellz(s,205,k,LENS[0],LENS[1],lx,ly); z=s.k*k; X,Y=s.X(lx,ly); _,_,a_,b0,r=LENS
    m=M._paint(np.zeros((1920,1080,3),np.float32),lambda c:(c.save(),c.translate(X,Y),c.rotate(r),c.scale(a_*z,b0*z),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255
    o=cv2.warpAffine(was,np.float32([[Z_,0,X-X*Z_],[0,Z_,Y-Y*Z_]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*1.06+np.float32((16,14,12)); s.q=s.q*(1-m)+o*m
    return s.pt(lambda c:(c.save(),c.translate(lx,ly),c.rotate(r),c.scale(k,k),c.move_to(-9,-21),c.curve_to(-16,-10,-16,4,-12,14),c.restore(),c.set_source_rgba(1,1,1,.75),c.set_line_width(2.),c.stroke()))
def lens(t):
    u=t-T["lens"]; s=still("F/l",lambda s:(carin(s),setattr(s,"q",dusk(s.q,NIGHT)),s)[-1],-98,1106,336); rag(s); s.tint=FIG; n=113 if u<.86 else 506; hop=-3*math.sin(math.pi*cl((u-.86)/.14)) if u<1.0 else -3.5*abs(math.sin(math.pi*(u-1.24)/.16)) if 1.24<u<1.40 else 0
    f=lambda s:nseat_(s,n,hop); f(s); bagk(s,"wet",HX-3,HY+17,f); a=eo((u-.14)/.26); lens205(s,HX-3.3-22*(1-a),HY+3.6-6*(1-a),.54); s.tint=None
    for d in (.05,.22,.40):
        v=u-d
        if 0<=v<.22: s.pt(lambda c:drop(c,112,1100+v*1250,3.6,0,1.8))
    return bub(s,u,.34,1.90,"Whose is this?",44,250,520,166,76,s.X(HX-89,1390),170)
def nseat_(s,n,dy=0): h,w=g(n).shape[:2]; return cellz(s,n,.50,w*.45,h*.64,HX+4,HY+8+dy)
# ---------- 10
def lift_(s,dy=0): return W4.lift(s,y=HY+15+dy)
def reach(t):
    u=t-T["reach"]; x=218+34*(1-eo((u-.10)/.26)); pull=2.2*math.sin(math.pi*cl((u-.62)/.12)) if u<.74 else 2.2*math.sin(math.pi*cl((u-.86)/.12)) if u<.98 else 0; x0,y0,W=-6,478,290
    def base(s):
        s.q[1240:1400,80:172]=s.q[1240:1400,180:272]; s.q=dusk(s.q,NIGHT); return beam(s,((-60,380),(110,380),(330,800),(330,1050),(140,1050)))
    s=still("H/r",base,x0,y0,W)
    if u>=.08: over_sill(s,58,x-pull,578+pull*.4)
    keep=s.x0,s.y0,s.k; s.k=1080/205.; s.x0,s.y0=HX-452/s.k,HY-1455/s.k; s.pt(lambda c:(c.rectangle(-900,1462,2000,420),c.set_source_rgb(.118,.125,.215),c.fill())); q=s.q.copy()
    C_=BG("carmask",lambda:cmask(s)); s.q=q*(1-C_[...,:1]/255)+BG("carpic",lambda:cpic(s)); s.tint=MOON
    if u<.30: f=lambda s:nseat(s,506); f(s); bagk(s,"wet",HX+2,HY+13,f)
    else: v=u-.30; lift_(s,-5*math.sin(math.pi*cl(v/.14))-(3.2*math.sin(math.pi*cl((u-.74)/.12)) if u>.74 else 0))
    s.tint=None; s.x0,s.y0,s.k=keep; return s
def cmask(s): z=on(np.zeros((1920,1080,3),np.float32),s.x0,s.y0,1080/s.k); w=on(np.full((1920,1080,3),255.,np.float32),s.x0,s.y0,1080/s.k); carin(z); carin(w); return 255-(w.q-z.q)
def cpic(s): z=on(np.zeros((1920,1080,3),np.float32),s.x0,s.y0,1080/s.k); carin(z); return z.q*np.float32((.74,.68,.66))
def hole(t):
    u=t-T["hole"]; s=still("H/h",lambda s:(carin(s),setattr(s,"q",dusk(s.q,NIGHT)),beam(s,((40,960),(190,960),(430,1500),(430,1690),(95,1690)),1.5),s)[-1],40,962,408); rag(s); s.tint=MOON; lift_(s,-5*math.sin(math.pi*cl((u-.30)/.14)) if u<.5 else -5*math.sin(math.pi*cl((u-.66)/.14)))
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; lens205(s,x-1-14*(1-eo((u-.06)/.22)),HOLE-5*(1-eo((u-.06)/.22)),.60,1.9); s.tint=None; return s
# ---------- 11: wet 6 frames, lifts 4, half 6, falls 4, the lion
LW=102.
def lap(key,state,peel,x0,y0,W):
    def mk(s):
        s.q=cv2.GaussianBlur(s.q,(0,0),9); cx0,cx1,cy0,cy1=230,700,300,1000
        for n in ("back","dent"): s.st(N.sub(carp(n),cx0,cy0,cx1,cy1),.40,958-cx0,1010-cy0,X0,Y0)
        s.q=dusk(s.q,(.72,.66,.64)); s.tint=(.97,.95,.94); f=lambda s:nseat(s,113); f(s); bagk(s,state,HX+6,HY+15,f,peel); s.tint=None; return s
    return still("H/"+key,mk,x0,y0,W)
LX0,LY0=HX+6-LW/2,1266.
def lion(t):
    f=int(round((t-T["lion"])*30)); st=("wet",None) if f<6 else ("lift",.07 if f<8 else .15) if f<10 else ("half",.30 if f<13 else .47) if f<16 else ("gone",None)
    s=lap("x%s%s"%st,*st,LX0,LY0,LW)
    if f>=16:
        v=(f-16)/30.
        if v<.34: P=D2.sticker(.080*s.k,wet=True); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,HX+8+40*v,HY+2+40*v+640*v*v,-170*v)
    live(s)
    if f%30>=18: s.q=_pt(s.q,lambda c:(c.arc(139,292,15.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)                      # the camera's lamp blinks
    return s
# ---------- 12: his room
@b.once
def side_dad():
    """he looks at his television: the seated side view of his turn sheet, whole, mirrored"""
    a=cv2.imread("/home/claude/ag/heist/dad/T_turn.png").astype(np.float32)[2*256+4:3*256-4,2*256+4:3*256-4]; P=NB.up2(np.dstack([a,np.ones(a.shape[:2],np.float32)]),3.7)[...,:3]; bgc=np.median(a[:20].reshape(-1,3),0); A=cv2.resize(a,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_CUBIC); d=np.abs(A-bgc).max(2); n,l,s,_=cv2.connectedComponentsWithStats(((d<26)|(A.min(2)>205)).astype(np.uint8),connectivity=4); e=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]); out=np.isin(l,[q for q in e if q])
    for q in range(1,n):
        if s[q,4]>900 and np.abs(A[l==q].mean(0)-bgc).max()<9: out|=l==q
    m=1-out.astype(np.float32); n,l,s,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8)); m=(l==1+s[1:,4].argmax()).astype(np.uint8); m=cv2.erode(m,el(4)); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6); al=np.clip((al-.5)*2+.5,0,1)[...,None]; return np.dstack([P*al,al])[:,::-1].astype(np.float32).copy()
def tvp(near,w,h):
    """his television's picture: the same one; then the camera at the car goes closer"""
    W,x0,y0=(138.,HX+6-69,1277.) if not near else (70.,HX+6-35,1355.); q=lap("tv%d"%near,"gone",None,x0,y0,W).q.copy(); hh=int(1080*h/w); c=q[:hh].copy(); z=1080/w; return _pt(c,lambda c_:(c_.rectangle(20*z,18*z,104*z,40*z),fill(c_,(.88,.12,.14)),c_.arc(39*z,38*z,6.5*z,0,7),fill(c_,(1,1,1)),c_.select_font_face("Lilita One"),c_.set_font_size(27*z),c_.move_to(53*z,47.5*z),c_.set_source_rgb(1,1,1),c_.show_text("LIVE")),1)
def clubroom(deg,card,near):
    sys.path.insert(0,"/home/claude/ag/heist/club"); import club_kit as K_; from sheets import cell
    TX,TY,TW,TH=30,840,540,566; D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,407,1.42,deg); im=plaque(im,300,650,102)
    if card=="side": p=side_dad(); ys=np.where(p[...,3].max(1)>.5)[0][0]; im=_st(im,p,1.,p.shape[1]/2,ys,800,812,z=1)
    else: p=cell("dad16",card); x0,y0,x1,y1=b.box(p); im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496,z=1)
    im=K_.table(im,"front",.86); g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); [K_.card(c_,586+i*9,1492+i*2,-.16+.09*i,1.15) for i in range(3) if card==4]; im=K_.over(im,g_); return N.tvset(im,tvp(near,TW-52,TH-78),TX,TY,TW,TH)
def club(t):
    u=t-T["club"]; card=at([(0,1),(.40,"side"),(1.12,1),(1.34,2),(1.48,3),(1.62,4)],u)[1]; deg=180-30*int(cl((u-1.84)/.40)*6.001) if u<2.28 else 30 if u<2.345 else 0; near=u>=.56; s=on(BG(("club",deg,card,near),lambda:clubroom(deg,card,near)),0,0,1080)
    if int(round(u*30))%30>=18: s.q=_pt(s.q,lambda c:(c.arc(30+26+39,840+26+38,7.6,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    return bub(s,u,2.36,9,"We're open.",486,560,450,150,80,(611,988),535)
FN=dict(ask=street,me=street,vale=vale,son=son,shot=street,pam=pam,lens=lens,suz=suzan,cain=cain,reach=reach,hole=hole,lion=lion,club=club)
def frame(f): t=f/FPS+1e-4; k=[q for q in SC if t>=T[q]-1e-3][-1]; return FN[k](t).out()
NF=int(round(T["end"]*FPS))
ST={"1":.9,"2":2.0,"3":3.1,"4":4.3,"5a":4.97,"5b":5.20,"5c":5.86,"6a":6.62,"6b":7.10,"6c":7.36,"7":9.1,"8a":10.1,"8b":10.6,"9":11.84,"10a":13.44,"10b":14.8,"11a":15.52,"11b":15.86,"12a":17.76,"12b":19.9}
CP={"1":("0,0","„Who stole the bag?“","Aliarmas dar mirksi. Vagis už nugaros."),"2":("1,4","„Me.“","Niekas neatsisuka."),"3":("2,6","„No comment.“","Mažiau nei 1 s."),"4":("3,6","„I'm asleep.“","Lempa užgesinta, žaidimas ne."),"5a":("4,96","ŠŪVIS","Vamzdis tiesiai į skylę."),"5b":("5,2","ATATRANKA","Pistoletas ir kepurė pašoka."),"5c":("5,9","Į DĖKLĄ","Pistoletą įsideda."),"6a":("6,6","PAM KAVA","Šūvis trūkteli puodelį."),"6b":("7,1","VIENAS LAŠAS","Kamera leidžiasi su juo."),"6c":("7,4","PATAIKO","Į lipduką. Krepšys šlapias."),"7":("7,8","„Whose is this?“","Stiklas ant lipduko, YES. tik vienas."),"8a":("9,7","„Ask…","Užsidengia akis."),"8b":("10,3","…him.“","Parodo į Cainą."),"9":("11,0","„Not mine!“","Perukas pašoka."),"10a":("12,9","CAIN SIEKIA","Trūksta delno."),"10b":("14,1","SKYLĖ","Krepšys jam už nugaros."),"11a":("15,2","LIPDUKAS","Atsilupa ir nukrinta."),"11b":("15,9","LIŪTAS","Tyla. Šypsena ta pati."),"12a":("17,5","PAŽIŪRI","Į televizorių. Pauzė."),"12b":("19,4","„We're open.“","Kortos padėtos, lentelė apsivertė.")}
if __name__=="__main__":
    if AF[0]=="lapas": import inspect; V.ME6,V.CAP=ME8,CP; exec(inspect.getsource(V.sheet).replace("kadrai v3","kadrai v5 (iš filmo)").replace("21,5 s","20,9 s"),V.__dict__); V.sheet(name="Not_Mine_kadrai_v5.png"); sys.exit()
    if AF[0]=="kadrai": [cv2.imwrite(ME8+"st/%s.png"%k,frame(int(round(x*FPS)))) for k,x in ST.items() if len(AF)<2 or k in AF[1:]]; sys.exit()
    if AF[0].endswith(".png"):
        L=[]; w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8"))
        for x in AF[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(AF[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)])); sys.exit()
    a,z=(int(x) for x in AF[1].split("-")); oh=OWD*16//9; t0=time.time(); import resource
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",AF[0]],stdin=subprocess.PIPE); last=None; CUT=[int(math.ceil(v*FPS-.01)) for v in T.values()]
    for f in range(a,z):
        c0=max([q for q in CUT if q<=f]); q=f if 203<=f<224 else c0+(f-c0)//2*2                 # the falling drop on ones: two frames are a whole floor
        if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait(); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
