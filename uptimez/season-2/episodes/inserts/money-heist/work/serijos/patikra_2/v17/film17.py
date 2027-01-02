"""Going Up v17: film16 through the full gate. Same story, lines, length; changed only: bubbles come and go in 3 frames, in-between drawings at four pose changes, the lift door takes six frames,
   the camera's pull back eases out to the very end, Ruby gives her lips a last touch, every spoken line has a moving mouth (drawn over the speaker's own, one shape a sound, on ones).
   . /tmp/cv/env.sh; frame(n) -> 1080x1920, N17"""
import sys; C17=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2/v16")
from film16 import *; import film16 as M16,inspect
import soundfile as sf
_stick,_paint=E11._stick,E11._paint; F=G9["F"]; N17=N16; HERE17=S_+"patikra_2/v17/"
# ---------- bubbles: in over three pictures (a third, two thirds, whole; it grows a little past its size and back), out over three
BL={}; CUR=[None]; _raw=M12._b
def comp(im,a,al,s=1.):
    t,x,y,w,h,size,tip=a; L=BP.layer_of(lambda q:_raw(q,t,x,y,w,h,size,tip),1920,1080)
    if s!=1: X,Y=tip; L=cv2.warpAffine(L,np.float32([[s,0,X*(1-s)],[0,s,Y*(1-s)]]),(1080,1920),flags=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA)
    return BP.on(im,L*al)
IN=((.34,.94),(.67,1.0),(1.,1.025),(1.,1.01))
def bub17(im,t,x,y,w,h,size,tip,n=None):
    n=int((M12.NOW[0]-M12.ENT[t])*FPS+.02) if n is None else n; a=(t,x,y,w,h,size,tip); CUR[0]=a
    if n>=len(IN): return _raw(im,*a)
    return comp(im,a,*IN[max(0,n)])
_old=M12.bubp
for m_ in list(sys.modules.values()):
    d=getattr(m_,"__dict__",None)
    if d is None: continue
    for k_ in ("bub","bubp"):
        if d.get(k_) is _old: d[k_]=bub17
bubp=bub17
# ---------- the end: the door in six pictures; the pull back eases out until the last picture; her last touch
DOOR=[(909,909),(893,909),(866,909),(832,909),(800,909),(774,909)]+[(762,909)]*13+[(762,880),(762,845),(762,810)]; SWAP=7
REST=.010
def cam17(u): x,y,W=cam16(u); g=es(cl(u/1.2))*(1-es(cl((u-1.15)/1.45))); W*=1-REST*g; return FIX[0]*(1-W/1080),FIX[1]*(1-W/1080),W
LIP1=[(405,566),(450,566),(486,612),(520,680),(600,690),(700,800),(800,1100),(420,1100),(415,700)]
_src=open(S_+"patikra_2/v16/film16.py").read(); _r16=_src[_src.index("@S.once\ndef ruby16("):_src.index("RK_,RPX")]; assert "[np.int32(LIPSTICK)]" in _r16; exec(_r16.replace("def ruby16","def ruby17").replace("[np.int32(LIPSTICK)]","[np.int32(LIP1 if k==1 else LIPSTICK)]"),globals())
exec(inspect.getsource(M16.gatve).replace("ruby16(","ruby17("),globals()); MOU17=MOU16+[(2.24,(1,"grin")),(2.38,"grin")]
_s=inspect.getsource(M16.p10).replace("def p10","def p17").replace("n<4 else None","n<7 else None").replace("cam16(tc)","cam17(tc)").replace("MOU16","MOU17").replace('*((m,"") if isinstance(m,int) else (0,m))','*((m,"") if isinstance(m,int) else m if isinstance(m,tuple) else (0,m))')
a_='"Perfect.",236,1092,318,108,72,(712,1352)'; assert a_ in _s; b_9='X0,X1=int((a-V_[0])*z),int((c_-V_[0])*z);'; assert b_9 in _s; _s=_s.replace(b_9,b_9+' X1=min(X1,int((DOOR[n][0]-V_[0])*z)) if n<len(DOOR)-3 else X1;')          # nothing of him under the closing door
_s=_s.replace(a_,'"Perfect.",(236-V_[0])*z,(1092-V_[1])*z,318,108,72,((712-V_[0])*z,(1352-V_[1])*z)'); exec(_s,globals())
M12.TAB[:]=[(p17,k) if f is M16.p10 else (f,k) for f,k in M12.TAB]
BASE=M12.frame
# ---------- pose changes: a real drawing between, or the whole drawing leans the other way first and settles
P0=int(PE*FPS+.5)
def ot(o,x,l=0,s=1.): UP[0]=True; return view(ottow(o,x,l,s),*VO)
def lift3(name,i,h,x,up,flip,s=1.): UP[0]=True; y=R[4]; im=rooms(3.9,y,None,(),skip=((1,4),)); im=inl(im,y,lambda q,fl:fig(button(q,y,False),F(name,i),h,x,fl-up,flip,s)); return view(im,*E11.VT)
def turn():
    """he lowers his hand and turns to the room: reakcijos 16"""
    M12.NOW[0]=16.2667+1e-4; im=topr(16.2667,e=(0,1,1)); im=through(im,0,lambda q:fig(q,F("reakcijos",16),152,XC-6,R[0]+WH-2,True)); q=view(im,*V0); return E11.say(q,"Zero results.",60,1190,640,165,92,(CX[2]+46,b_(0)-8),V0)
FR={76:lambda:BASE(77),78:lambda:BASE(79), 113:lambda:ot(221,71,1.5),114:lambda:ot(221,66,4), 115:lambda:ot(222,72,-4),116:lambda:ot(222,67,-2),117:lambda:ot(222,61,1),118:lambda:ot(222,62,0),
    125:lambda:ot(226,80),126:lambda:ot(226,80),127:lambda:ot(224,72,0,.96),128:lambda:ot(224,72,0,.96), 139:lambda:lift3("tarp",4,150,XC,4,True),140:lambda:lift3("tarp",4,150,XC,8,True), 395:turn,396:turn}
# ---------- mouths
SH={"rest":(1,0,0,0),"M":(.84,0,0,0),"F":(.80,.20,1,0),"A":(.92,.95,.34,.45),"E":(1.,.60,.42,.35),"I":(1.,.42,.6,.1),"EE":(1.1,.34,.85,0),"O":(.56,.80,0,.2),"U":(.84,.62,.3,.3),"R":(.58,.36,.25,0),"S":(.95,.24,1,0),"L":(.84,.48,.4,.9),"K":(.86,.34,.35,.1)}          # half width, opening, teeth, tongue
def keys(L,t):
    for (a,p),(b,q) in zip(L,L[1:]):
        if a<=t<b: u=es((t-a)/(b-a)); return tuple(x+(y-x)*u for x,y in zip(SH[p],SH[q]))
W_={}
def loud(f,u):
    if f not in W_: a,r=sf.read(f); a=a.mean(1) if a.ndim>1 else a; a=a[max(0,np.where(np.abs(a)>.03)[0][0]-480):] if "perfetto" in f else a; W_[f]=(a,r,np.sqrt(np.convolve(a**2,np.ones(r//20)/(r//20),"same")).max())
    a,r,m=W_[f]; i=int(u*r); q=a[max(0,i-r//50):i+r//50]; return min(1.,float(np.sqrt((q**2).mean()))/m) if len(q) else 0.
def clean(im,P):
    """his own mouth goes, his skin stays"""
    P=np.float32(P); x0,y0=np.int32(P.min(0))-14; x1,y1=np.int32(P.max(0))+14; c=im[y0:y1,x0:x1].clip(0,255).astype(np.uint8); m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(np.round((P-(x0,y0))*16))],255,cv2.LINE_AA,4); im[y0:y1,x0:x1]=cv2.inpaint(c,(m>0).astype(np.uint8),4,cv2.INPAINT_TELEA); return im
def clean2(im,P):
    """the same where his jaw line runs close: only what is not skin inside P, filled with the skin beside it"""
    P=np.float32(P); x0,y0=np.int32(P.min(0))-6; x1,y1=np.int32(P.max(0))+6; c=im[y0:y1,x0:x1]; m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(np.round((P-(x0,y0))*16))],255,cv2.LINE_AA,4); sk=np.float32((140,187,252)); near=c[(m>0)&(np.abs(c-sk).max(2)<34)]; sk=np.median(near,0) if len(near)>20 else sk
    b=((np.abs(c-sk).max(2)>16)&(m>0)).astype(np.uint8); b=cv2.dilate(b,np.ones((3,3),np.uint8))&(m>100); a=cv2.GaussianBlur(b.astype(np.float32),(0,0),.7)[...,None]; im[y0:y1,x0:x1]=c*(1-a)+sk*a; return im
def mouth(im,cx,cy,hw,p,rot=0.,lift=0.,lw=2.6):
    w,o,te,to=p; w*=hw; h=o*hw*.95; l=lift*hw
    def f(c):
        c.translate(cx,cy); c.rotate(rot); c.set_line_cap(1); c.set_line_join(1)
        if h<hw*.10: c.move_to(-w,-l*.5); c.curve_to(-w*.5,l*.7,w*.5,l*.7,w,-l*.5); c.set_source_rgb(.20,.09,.08); c.set_line_width(lw*1.15); c.stroke(); return
        t_=-h*.42
        def path(): c.new_path(); c.move_to(-w,-l*.6); c.curve_to(-w*.6,t_-h*.05,w*.6,t_-h*.05,w,-l*.6); c.curve_to(w*.86,h*.80,-w*.86,h*.80,-w,-l*.6); c.close_path()
        path(); c.set_source_rgb(.27,.07,.09); c.fill_preserve(); c.save(); c.clip()
        if to>.05: c.save(); c.translate(0,h*(.62-.30*max(0,to-.5))); c.scale(w*.62,h*.34*min(1,to+.4)); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.84,.37,.37); c.fill()
        if te>.03: c.rectangle(-w,t_-h*.3,2*w,h*(.30+.85*te)); c.set_source_rgb(.99,.98,.95); c.fill()
        c.restore(); path(); c.set_source_rgb(.20,.09,.08); c.set_line_width(lw); c.stroke()
    return _paint(im,f,1)
def robo_mouth(im,p):
    cx,cy=180.,832.; w,o,te,to=p; w*=25; h=o*27; col=tuple(float(v)/255 for v in im[int(cy)-24,int(cx)][::-1])
    def f(c):
        c.rectangle(cx-34,cy-17,68,31); c.set_source_rgb(*col); c.fill(); c.translate(cx,cy); c.set_source_rgb(.655,.945,1.); c.set_line_width(8); c.set_line_cap(1)
        if h<4: c.move_to(-w,-6); c.curve_to(-w*.5,8,w*.5,8,w,-6); c.stroke(); return
        c.save(); c.scale(w,h*.5+1); c.arc(0,-.05,1,0,7); c.restore(); c.stroke()
        if te>.8: c.move_to(-w+4,0); c.line_to(w-4,0); c.set_line_width(4); c.stroke()
    return _paint(im,f,1)
B_9=S_+"patikra_2/v9/balsai/"; B_12=S_+"patikra_2/v12/balsai/"; B_2=S_+"s2/balsai/"
T0=dict(guard=new(.52),vote=new(12.48),zero=new(15.42),perf=start16(p4)+.21,shh=new(6.76))
KG=[(-.07,"rest"),(.0,"K"),(.09,"A"),(.20,"A"),(.27,"R"),(.33,"L"),(.38,"L"),(.45,"I"),(.53,"S"),(.62,"S"),(.74,"rest")]
KV=[(-.07,"E"),(.0,"F"),(.07,"F"),(.16,"O"),(.25,"U"),(.33,"L"),(.40,"M"),(.50,"rest"),(.57,"M"),(.63,"K"),(.72,"A"),(.80,"E"),(.88,"EE"),(.98,"L"),(1.06,"I"),(1.17,"E")]
KZ=[(-.07,"rest"),(.02,"S"),(.12,"EE"),(.19,"I"),(.24,"R"),(.32,"O"),(.39,"U"),(.44,"R"),(.50,"E"),(.57,"S"),(.66,"U"),(.72,"L"),(.77,"L"),(.84,"S"),(.91,"S"),(1.0,"rest")]
KP=[(-.10,"EE"),(-.03,"M"),(.01,"M"),(.06,"E"),(.11,"R"),(.17,"F"),(.24,"F"),(.29,"E"),(.35,"L"),(.43,"L"),(.52,"O"),(.58,"O"),(.68,"E"),(.76,"EE")]
TR={}
def track(im):
    """where Cain's face is in the handshake clip: his eyes and nose are followed (frame 290: 210..275 x 712..754)"""
    if "t" not in TR:
        TR["t"]=cv2.imread(S_+"patikra_2/v17/lopas_290.png")      # the same 64x40 px of the film before the gates, frame 290
    a=im[690:800,170:310].clip(0,255).astype(np.uint8); q=cv2.matchTemplate(a,TR["t"],cv2.TM_SQDIFF); _v,_w,(x,y),_z=cv2.minMaxLoc(q); g=lambda l,m,r:0 if l+r-2*m<1e-6 else .5*(l-r)/(l+r-2*m)
    dx=g(q[y,x-1],q[y,x],q[y,x+1]) if 0<x<q.shape[1]-1 else 0; dy=g(q[y-1,x],q[y,x],q[y+1,x]) if 0<y<q.shape[0]-1 else 0; return x+dx+170-208,y+dy+690-712
def speak(im,n):
    t=n/FPS+1/FPS; im=im.astype(np.float32) if im.dtype!=np.float32 else im
    def sc(p,f,u): k=.80+.30*loud(f,u); return (p[0],p[1]*k,p[2],p[3])
    u=t-T0["guard"]; p=keys(KG,u)
    if p and n<37:
        im=im.copy(); cx,cy,w=(817.5,805.,14.5) if n<32 else (818.5,806.,11.); im=clean(im,[(cx-w*1.15,cy-3),(cx-w*.5,cy-7),(cx+w*.5,cy-7),(cx+w*1.15,cy-3),(cx+w*1.15,cy+4),(cx-w*1.15,cy+5)]); return mouth(im,cx,cy,w,sc(p,B_12+"guard.wav",u),0,-.18,2.6)
    u=t-T0["vote"]; p=keys(KV,u)
    if p and n>=282:
        dx,dy=track(im); im=im.copy(); q=lambda x,y:(140+(x-600)*.28333+dx,640+(y-600)*.28333+dy); im=clean2(im,[q(908,1000),q(960,1012),q(1034,1020),q(1038,1032),q(1030,1056),q(1016,1076),q(990,1078),q(950,1062),q(915,1030)]); X,Y=q(973,1040); return mouth(im,X,Y,15.5,sc(p,B_9+"vote.wav",u),.14,.42,2.4)
    u=t-T0["zero"]; p=keys(KZ,u)
    if p: return robo_mouth(im.copy(),sc(p,B_2+"zero.wav",u))
    u=t-T0["perf"]; p=keys(KP,u)
    if p and n<P0:
        im=im.copy(); im=clean(im,[(418,657),(440,664),(463,666),(486,664),(510,657),(508,672),(490,689),(463,695),(438,689),(420,672)]); return mouth(im,463,674,39.,sc(p,"/home/claude/ag/heist/ep1/voices/A1_perfetto.wav",u),0,.40,3.6)
    u=t-T0["shh"]
    if 0<=u<.62:                                                     # "Shh!": his lips are pushed out behind the finger, the breath comes in the voice's own strength
        a=loud(B_2+"shh.wav",u); g=min(1.,u/.08)*min(1.,(.62-u)/.12); o=g*(1.6+2.6*a+.7*math.sin(u*48)); k=n%3
        def f(c):
            c.save(); c.translate(217.5,838.5); c.scale(5.2,max(.6,o)); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.27,.07,.09); c.fill_preserve(); c.set_source_rgb(.30,.13,.10); c.set_line_width(1.8); c.stroke()
        return _paint(im.copy(),f,1)
    return im
def body(n): CUR[0]=None; q=FR[n]() if n in FR else BASE(n); BL[n]=CUR[0]; return q
CUTN=[int(round(q[1]*30)) for q in json.load(open(HERE17+"cuts.json"))]
def frame(n):
    for j in (n-2,n-1):
        if j>=0 and j not in BL: body(j)
    q=body(n); M12.NOW[0]=0; q=speak(np.asarray(q),n)
    if BL[n] is None:
        for j,al in ((n-1,.67),(n-2,.34)):
            if j>=0 and BL[j] and not any(j<c<=n for c in CUTN): q=comp(q.astype(np.float32),BL[j],al); break
    return np.clip(q,0,255).astype(np.uint8)
