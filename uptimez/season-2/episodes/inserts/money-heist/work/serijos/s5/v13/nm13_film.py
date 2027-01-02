"""Not Mine, round 4, on top of ../v12/nm12_film.py: Tomas's drawings of Cain's fall (nauji/cbA, cbB); the bang in the close camera; "Me." in his own voice. The casino of v12 as it is.
   . /tmp/cv/env.sh; python3 nm13_film.py SHEET.png t,t,t | OW=540 python3 nm13_film.py OUT.mkv a-b | python3 nm13_film.py laikai"""
import sys; A13=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v12")
import nm12_film as Z12; from nm12_film import *; R,Q,M3,F,N1=Z12.R,Z12.Q,Z12.M3,Z12.F,Z12.N1; _pt=R._pt; K8=Q.K8
TOLD=dict(ask=0.,me=1.40,vale=2.40,son=3.68,shot=4.68,pam=6.06,drop=7.62,close=8.46,lens=9.56,suz=10.94,cain=12.18,run=13.42,reach=14.28)
# dead air out: "Me." .20, sticker close-up .13, Suzan .10 s
CUT_=dict(ask=0,me=0,vale=.2,son=.2,shot=.2,pam=.2,drop=.2,close=.2,lens=1/3.,suz=1/3.,cain=13/30.,run=13/30.,reach=13/30.)
T.update({k:TOLD[k]-CUT_[k] for k in TOLD}); T0=433                         # the picture in which he leans too far
T.update(hole=495/30.,lion=513/30.,club=513/30.+1.47,end=513/30.+1.47+4.30)
TS=N1.TS=R.TS=F.TS=M3.TS=Q.TS=155/30.; R.CLOSE=TS-T["shot"]
M3.SAY.update(son=T["son"]+.08,suzan=T["suz"]+.14,cain=T["cain"]+.30,open=T["club"]+2.60,me=T["me"]+.08)
M3.W_["me"]=M3.sf.read("/home/claude/ag/heist/garsai/filipe_1.wav")
_talk=R.talk
def talk(t):
    s=_talk(t); u=t-T["me"]; o=M3.lev("me",t) if u>=.10 else 0.
    if o>0: k,px,py,x,y,_=Q.vieta9(15); p=Q.whole5(15); M3.lips(s,x+(304-px)*k,y+(173.5-py)*k,44*k,min(o,.5),M3.skinof(p,296,150,312,154),-.05,(.56,.24)); 
    return bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(93,1309),160) if o>0 else s
R.talk=talk
# ---------- the bang
BK=.295; CAM=(38,1046,334); DOOR=1361; HIT=T0+20; SEC=HIT+13; S5_,S6_,S7_=SEC,SEC+9,SEC+16
KNOT=dict(B1=(292,428),B2=(286,437),B3=(298,250),B4=(260,268),B5=(230,145),B6=(186,222),A7=(190,261))
@b.once
def cb(n): a=cv2.imread("/home/claude/ag/heist/serijos/nauji/cb%s_%s.png"%(n[0],n[1]),-1).astype(np.float32); a[...,3]/=255.; a[...,:3]*=a[...,3:]; return a
def cain13(s,n,x,y,rot=0): s.tint=(.93,.90,.90); M3.st_rot(s,cb(n),BK,KNOT[n],x,y,rot); s.tint=None
LIE=dict(B4=(250,DOOR-1.5),B3=(256,DOOR-4.),B5=(256,DOOR-1.5),B6=(251,DOOR-16.),A7=(251,DOOR-23.5))
def lie(s,n,d): x,y=LIE[n]; under(s,278,DOOR+d); cain13(s,n,x,y+d)
def sp(f,A): return Z12.spring(f/30.,A)
def dip13(f): return sp(f-HIT,12.)+sp(f-SEC,5.) if f>=HIT else 0.
def lines(s,f):
    """short lines of the hit, two drawings, then gone"""
    i=(f-HIT)//2
    if 0<=i<2:
        L=[(x,y,a) for x,y,a in ((196,1352,200),(188,1330,214),(199,1306,232),(352,1352,-22),(357,1328,-36),(349,1303,-54),(300,1292,-82))]
        def g(c):
            c.set_line_cap(1)
            for w,col in ((6.4,INK),(3.4,(1,.96,.80))):
                for x,y,a in L: a=math.radians(a); q=4+9*i; n=15-4*i; c.move_to(x+q*math.cos(a),y+q*math.sin(a)); c.line_to(x+(q+n)*math.cos(a),y+(q+n)*math.sin(a)); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        s.pt(g)
def street13(s): s.pt(lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.055,.11,.75),c.fill())); s.q=dusk(s.q,(.80,.75,.73)); return s
def thief(s,f,d):
    v=(f-HIT)/30.; pl=CURL; k_="lift"
    if f>=HIT+2: k_="half"; pl=.34 if f<HIT+5 else .40 if f<SEC else .44 if f<SEC+3 else .46
    w=cl((v-.03)/.27); h=-17*4*w*(1-w) if v<.30 else 0.; w=cl((f-SEC-1)/5.); h+=-5*4*w*(1-w) if f>SEC else 0
    r=0 if v<0 else at([(0,2),(.07,-7),(.17,6),(.27,-3),(.36,0),((SEC-HIT+1)/30.,2),((SEC-HIT+4)/30.,0)],v)[1]
    s.tint=MOON; lifted(s,r,k_,pl,None,d+h); s.tint=None
def reach(t):
    """one camera from his peek to the thumb: window, thief, the car's seats"""
    f=int(round((t-1e-4)*30)); u=t-T["reach"]; d=dip13(f); s=still("R4/c13",street13,*CAM); car(s,d,-.16*d); q=f-T0
    if f>=HIT:
        lines(s,f)
        if f<HIT+8: lie(s,"B4",d)
        elif f<SEC: w=(f-HIT-7)/6.; x,y=LIE["B3"]; cain13(s,"B3",x,y+d-15*4*w*(1-w))
        else: lie(s,"B5" if f<S6_ else "B6" if f<S7_ else "A7",d)
        thief(s,f,d)
    elif q<4:
        r=0 if u<.32 or q>=0 else Q.key2(Q.REACH,u-.32)[3]; s.tint=MOON; lifted(s,r,"lift",CURL); s.tint=None
        if u<.32: Q.peek(s,at([(0,30),(.066,8),(.13,-6),(.26,4)],u)[1])
        elif q<0: n,fx,th,_=Q.key2(Q.REACH,u-.32); K8.out8(s,n,fx,th)
        else: K8.out8(s,"s14",197+q//2,(-38,-25)[q//2])
    else:
        thief(s,f,0)
        if q<8: Z12.cain_(s,"s14" if q<6 else "s16",206+2*(q>=6),1226-3*(q>=6),-9 if q<6 else 0)              # his feet are off the sill
        else:
            g_=max(0,q-10)/30.; n="B1" if q<12 else "B2"; p=(q-8)/12.; cain13(s,n,206+44*p,1222+(DOOR-1.5-1222)*(g_*3.)**2)     # a tiny hang, then gravity
    return s
def wide(t):
    """Mr. Mustard, and behind him the thumb; nobody turns"""
    s=still("R4d/b13",street13,8,962,408); car(s,0,0); rag(s); lie(s,"A7",0); s.tint=MOON; lifted(s,0,"half",.46); s.tint=None; u=t-T["hole"]
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; F.lens205(s,x-1+2.2*math.sin(math.pi*cl((u-.12)/.36)),HOLE,.60,1.9); s.tint=None; return s
FN.update(reach=reach,hole=wide); frame=F.frame
def shown(f): R.NOW.update(q=f,f=10**6); return frame(f)
ONES=lambda f:int(T["drop"]*30)<=f<int((T["drop"]+.52)*30) or T0<=f<S5_+12
if __name__=="__main__" and A13:
    if A13[0].endswith(".png"):
        w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
        for x in A13[1].split(","): f=int(x[1:]) if x[0]=="f" else int(round(float(x)*30)); a=cv2.resize(shown(f),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A13[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
    elif A13[0].endswith(".mkv"):
        import resource,time,json
        a,z=(int(x) for x in A13[1].split("-")); OWD=540; oh=960; t0=time.time(); C_=R.CUTS(); last=None; NOW=R.NOW
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",A13[0]],stdin=subprocess.PIPE)
        for f in range(a,z):
            c0=max(c for c in C_ if c<=f); q=f if ONES(f) else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
            if last is None or last[0]!=q or 0<=f-NOW["last"]<5: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.write(last[1])
        p.stdin.close(); p.wait(); json.dump(NOW["log"],open(A13[0][:-3]+"json","w")); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
    elif A13[0]=="laikai": import json; json.dump(dict(T=dict(T),TS=TS,hit=HIT/30.,second=SEC/30.,lean=T0/30.,fall=(T0+8)/30.,cuts=[[a,round(c/30.,4),round(z/30.,4)] for a,c,z in zip(T,R.CUTS(),R.CUTS()[1:])]),open(A13[1],"w")); print(R.CUTS(),open(A13[1]).read())
