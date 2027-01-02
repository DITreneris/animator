"""Not Mine, the polish after the outside audit, on top of ../v14/nm14_film.py. PAB=B in the environment: the other ending ("Mine.").
   . /tmp/cv/env.sh; python3 nm15_film.py SHEET.png t,f120 | python3 nm15_film.py OUT.mkv a-b | python3 nm15_film.py laikai OUT.json | python3 nm15_film.py juosta"""
import sys,os; A15=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v14"); ME15="/home/claude/ag/heist/serijos/s5/v15/"; B_=os.environ.get("PAB")=="B"
import nm14_film as Z14; from nm14_film import *; Z13,Z12,R,Q,M3,F,N1,K8=Z14.Z13,Z14.Z12,Z14.R,Z14.Q,Z14.M3,Z14.F,Z14.N1,Z14.K8; _pt=R._pt
# ---------- the new times, in frames: Pam -19, "Whose is this?" -3, "Ask him." -7, the stairs -16, then +6 Otto, +4 the miss, -2 after the second hit
for _k,_n in dict(drop=19,close=19,lens=19,suz=22,cain=29,run=29,reach=45,hole=37,lion=37,club=37,end=37).items(): T[_k]-=_n/30.
T0,HIT,SEC=402,426,439; S5_,LIVEF,S6_,S7_=445,448,454,456
for _m in (Z13,Z14): _m.T0,_m.HIT,_m.SEC,_m.S5_,_m.S6_,_m.S7_=T0,HIT,SEC,S5_,S6_,S7_
M3.SAY.update(suzan=T["suz"]+.14,cain=T["cain"]+.30,open=T["club"]+2.60,whose=T["lens"]+.06); _a,_r=M3.sf.read(ME15+"balsai/whose.wav"); M3.W_["whose"]=(_a/abs(_a).max()*.75,_r)
# ---------- "Me.": open, wide, shut; then his own grin
ME_=((0,None),(.10,.5),(.17,1.),(.37,.5),(.47,0.),(.66,None))
def talk(t):
    s=Z13._talk(t); u=t-T["me"]; o=at(ME_,u)[1] if u>=0 else None
    if o is None: return s
    k,px,py,x,y,_=Q.vieta9(15); p=Q.whole5(15); X,Y=x+(304-px)*k,y+(173.5-py)*k; w=44*k; sk=M3.skinof(p,296,150,312,154)
    if o>0: M3.lips(s,X,Y-.5*(o>.5),w*(1. if o<1 else .92),o,sk,-.05,(.56,.27))
    else: s.pt(lambda c:(c.save(),c.translate(X,Y),c.rotate(-.05),c.scale(w*.56,w*.24),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*sk),c.fill(),c.move_to(X-w*.27,Y-w*.03),c.curve_to(X-w*.1,Y+w*.07,X+w*.1,Y+w*.06,X+w*.28,Y-w*.06),c.set_source_rgb(*INK),c.set_line_width(w*.07),c.set_line_cap(1),c.stroke()))
    return bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(93,1309),160)
R.talk=talk
# ---------- the shot: the kick goes through the whole man, and he holds it longer
N1.TAIL11=(22,23,24,24,24,25,26,27); KICK=(-3,-8,-9,-7,-5,-4,-3,-3); _st14=FN["shot"]
def shot(t):
    f=int(round((t-TS)*30)); g=f-N1.FL
    if g<0: return _st14(t)
    m0=F.MUX; F.MUX=m0+KICK[min(g//2,7)]
    try: return _st14(t)
    finally: F.MUX=m0
# ---------- Pam: the mug is at her lips when we come; her pupils go small; the spray; stone again
K8.PY0-=K8.PW*16/9*.135                                                  # the camera a little higher: under her only wall, not the top of Cain's window
LIPS_=10/30.; PO=R.PBANG-LIPS_; E46=((164.,165.5,13.4,152),(261.,165.5,13.4,152)); _pam14=FN["pam"]
@b.once
def startled():
    """the very drawing with the mug at her lips; her own pupils half as big in the same whites"""
    p=M3.pamf(46).copy(); h,w=p.shape[:2]; c=p[...,:3]
    for x,y,r,lid in E46:
        d=cv2.circle(np.zeros((h,w),np.float32),(int(x*8),int(y*8)),int((r+1.4)*8),1,-1,cv2.LINE_AA,3); d[:lid]=0; d=cv2.GaussianBlur(d,(0,0),.5)[...,None]; q=cv2.circle(np.zeros((h,w),np.float32),(int(x*8),int((y-1.5)*8)),int(5.6*8),1,-1,cv2.LINE_AA,3)[...,None]; c[:]=c*(1-d)+252*d; c[:]=c*(1-q)+np.float32((22,16,24))*q
    return p
def pam(t):
    u=t-T["pam"]; j=u-LIPS_
    if j>=R.JF: return _pam14(t+PO)
    def mk(s):
        def f(s): p=startled() if j>=0 else M3.pamf(46); M3.st_rot(s,p,M3.KP_*2,(0,0),PXL+(1 if j>=0 else 0),PYT-(2 if 0<=j<.066 else 0),0); return frontz(s,0,0,b.DESK)
        return inroom(s,0,0,f)
    return still(("P0" if j<0 else "E")+"/p15%d%d"%(j>=0,0<=j<.066),mk,K8.PX0,K8.PY0,K8.PW)
# ---------- "Ask him.": the light goes out sooner after the line
_suz=FN["suz"]
def suz(t): return _suz(t if t-T["suz"]<.90 else t+7/30.)
# ---------- he runs out of his room to the right; the stairs are only heard
def run(t): return Z14.run(min(t,T["run"]+9.6/30))
# ---------- the ground window: Otto turns his head, Cain pops out, reaches, and the bag is not there
HUS7=M3.HUS
for _n in ("226","222"): F.PLATES["O"+_n]=(lambda n:lambda:HUS7({(0,4)},act={(0,4)},ppl=("otto:"+n,)+M3.DARKP))(_n)
LEAN=((-99,0),(2,8),(4,16),(6,19),(8,18),(20,17),(22,14))
def thief(s,f,d=0):
    if f>=HIT:
        r0=Z13.lifted; x_=max(0.,1-(f-HIT)/4.)*12
        if x_:
            Z13.lifted=lambda s,r,*a:r0(s,r+x_,*a)
        try: return Z13.thief(s,f,d)
        finally: Z13.lifted=r0
    s.tint=MOON; lifted(s,at(LEAN,f-T0)[1],"lift",CURL); s.tint=None
def marks(s,f):
    """he is on the air: the same corner marks and LIVE as in the lion's picture"""
    N1.N.live(s)
    if (f-LIVEF)%30>=18: s.q=_pt(s.q,lambda c:(c.arc(139,292,15.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    return s
def reach(t):
    f=int(round((t-1e-4)*30)); q0=f-int(round(T["reach"]*30)); q=f-T0
    if f>=HIT:
        if f<S5_: s=Z14.reach(t) if f-HIT>=4 else first(t,f)
        else: d=dip13(f); s=still("R4/c13",street13,*CAM); car(s,d,-.16*d); lie(s,"B5" if f<S6_ else "B6" if f<S7_ else "A7",d); thief(s,f,d)
        return marks(s,f) if f>=LIVEF else s
    pl="O226" if q0<2 else "O222" if q0<4 else "R4"; s=still(pl+"/c13",street13,*CAM); car(s,0,0); u=(q0-6)/30.+1e-4
    if q<4:
        thief(s,f)
        if u<0: return s
        if u<.32: Q.peek(s,at([(0,30),(.066,8),(.13,-6),(.26,4)],u)[1])
        elif q<0: n,fx,th,_=Q.key2(Q.REACH,u-.32); K8.out8(s,n,fx,th)
        else: K8.out8(s,"s15",*((200,-44),(203,-40))[q//2])
    elif q<12: thief(s,f); Z12.cain_(s,"s14",*MISS[(q-4)//2])
    else:
        thief(s,f); w=(q-12)/12.; g_=max(0,q-14)/30.; cain13(s,"B1" if q<16 else "B2",238+16*w,1216+(DOOR-1.5-1216)*(g_*3.)**2)
    return s
MISS=((233,1219,-26),(236,1219,-28),(236,1220,-27),(238,1219,-24))
def first(t,f):
    """the hit: as before, but he comes back from his lean"""
    t0=Z14.thief; Z14.thief=thief
    try: return Z14.reach(t)
    finally: Z14.thief=t0
_wide=FN["hole"]
def wide(t): return marks(_wide(t),int(round((t-1e-4)*30)))
# ---------- ending B: "Mine.", and only then the sign
if B_:
    N1.LINE,N1.FLIP=1.92,2.66; M3.W_["open"]=M3.sf.read(ME15+"balsai/mine.wav"); M3.SAY["open"]=T["club"]+N1.LINE+.14
    def bubB(s,t,a,z,text,*q):
        old=R.say; R.say=Z12.side
        try: return R.bub(s,t,a,z,"Mine.",378,946,240,120,67,(757,990),1002)
        finally: R.say=old
    N1.bub=bubB
FN.update(shot=shot,pam=pam,suz=suz,run=run,reach=reach,hole=wide); frame=F.frame
def shown(f): R.NOW.update(q=f,f=10**6); return frame(f)
NF=int(round(T["end"]*30-.3)); ONES=lambda f:Z13.ONES(f) or HIT<=f<S5_+12
if __name__=="__main__" and A15:
    if A15[0].endswith(".png"):
        w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
        for x in A15[1].split(","): f=int(x[1:]) if x[0]=="f" else int(round(float(x)*30)); a=cv2.resize(shown(f),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A15[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
    elif A15[0].endswith(".mkv"):
        import resource,time,json
        a,z=(int(x) for x in A15[1].split("-")); t0=time.time(); C_=R.CUTS(); last=None; NOW=R.NOW
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",A15[0]],stdin=subprocess.PIPE)
        for f in range(a,z):
            c0=max(c for c in C_ if c<=f); q=f if ONES(f) else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
            if last is None or last[0]!=q or 0<=f-NOW["last"]<5: last=(q,cv2.resize(frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.write(last[1])
        p.stdin.close(); p.wait(); g={}
        for k,v in NOW["log"].items(): g[v]=max(k,g.get(v,0))
        json.dump({v:k for k,v in g.items()},open(A15[0][:-3]+"json","w")); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
    elif A15[0]=="laikai":
        import json; C_=R.CUTS()[:-1]+[NF]; json.dump(dict(N=NF,T=dict(T),TS=TS,hit=HIT/30.,second=SEC/30.,lean=T0/30.,fall=(T0+12)/30.,limp=S5_/30.,live=LIVEF/30.,smile=S7_/30.,line=T["club"]+N1.LINE,flip=T["club"]+N1.FLIP,cuts=[[{"hole":"wide"}.get(a,a),round(c/30.,4),round(z/30.,4)] for a,c,z in zip(T,C_,C_[1:])]),open(A15[1],"w")); print(C_)
if A15==["juosta"]:
    from PIL import Image,ImageDraw,ImageFont
    C=((57,"6 „Me.“: plačiai"),(168,"5 Šūvio atatranka"),(180,"2 Puodelis jau prie lūpų"),(187,"Išgirdo šūvį"),(382,"1 Otto pasuka galvą"),(391,"Cain prie lango"),(403,"3 Pirštai prie rankenos"),(412,"Krepšio nebėra"),(450,"4 LIVE, guli"),(458,"Šypsena ir nykštys")); W=360; h=640; fo=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); I=Image.new("RGB",(12+5*372,2*(h+90)),(20,22,32)); g=ImageDraw.Draw(I); Z_=[]
    for i,(f,t) in enumerate(C):
        x=12+(i%5)*372; y=(i//5)*(h+90); q=shown(f); z=20
        while g.textlength(t,font=fo(z))>W-4: z-=1
        g.text((x+2,y+12),t,font=fo(z),fill=(255,226,110)); I.paste(Image.fromarray(cv2.resize(np.uint8(np.clip(q,0,255)),(W,h),interpolation=cv2.INTER_AREA)[...,::-1]),(x,y+44)); g.text((x+2,y+48+h),("%.2f s"%(f/30)).replace(".",","),font=fo(16),fill=(200,205,220)); Z_.append(np.uint8(np.clip(q,0,255)))
    I.save(R.OUTD+"Audito_Not_Mine.png"); k=lambda i,x,y,s:cv2.resize(Z_[i][y:y+s,x:x+s],(640,640)); cv2.imwrite("/tmp/a2/z.png",np.hstack([k(0,120,700,320),k(3,300,200,560),k(7,0,250,700),k(9,300,600,640)]))
