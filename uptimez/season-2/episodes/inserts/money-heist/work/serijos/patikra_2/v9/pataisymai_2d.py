"""Going Up v9 (2 Jan 2027, after two audits), on top of patikra_2/pataisymai_2c.py (v8); no older file is touched. The same commands:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_2d.py OUT.mkv a-b | python3 pataisymai_2d.py SHEET.png t,t,t (story seconds; F=1: film seconds)"""
import sys,os; V9="/home/claude/ag/heist/serijos/patikra_2/v9/"; sys.path.insert(0,V9); import laikas9; sys.modules["laikas"]=laikas9
P2C="/home/claude/ag/heist/serijos/patikra_2/pataisymai_2c.py"; _s=open(P2C).read(); exec(compile(_s[:_s.rindex("exec(compile(T,F")],P2C,"exec"))
# 40. the opening: no glow rings, only the bag with its light rim; "Guard this." sooner, the lift leaves with the last sound of it
block(40,('q=_paint(q,lambda c_:[(c_.arc(x,yb-12,R*(1.05-.5*u),0,7),c_.set_source_rgba(1,.95,.66,a_*(1-u)),c_.fill()) for R,a_ in ((92,.30),(74,.45),(58,.75))]); q=_stick','q=_stick'),
 ('("Guard this.",.66,1.56,','("Guard this.",.47,1.40,'),('p=5 if t<.60 else 10 if t<1.20','p=5 if t<.50 else 10 if t<1.16'),
 ('im=_stick(im,bag(),BK,600,812,BGX,BGY)','im=_stick(im,LIT(),BK,600,812,BGX,BGY)'))
# 41. the door: cut to it while the door is already moving, and back when he is already in the lobby: seen through its glass, then in the lift
LOB='''
def lobby(im,t):
    """he crosses the lobby behind the glass of the street door, then steps into the lift"""
    u=(t-2.96)/.38; x=XC-225*(1-u)**1.15; n=int(round(t*FPS))//2; o=im.copy(); q=man(im.copy(),F("reakcijos",16),150,x,RY[4]+WH+14-(0,3)[n%4<2],False); im=o
    for a,b in ((608,674),(688,754)): s=(slice(int(1126*Z),int(1272*Z)),slice(int(a*Z),int(b*Z))); im[s]=o[s]*.25+q[s]*.75
    return im
'''
block(41,('i=min(46,1+int(u/DIN*46)); i=i//1;','i=min(40,7+int(u/DIN*33.8));'),('    if t>=2.96: im=inside(im,y,lambda q: filipe(q,t,y,fl,n))','    if 2.96<=t<3.30: im=lobby(im,t)\n    if t>=2.96: im=inside(im,y,lambda q: filipe(q,t,y,fl,n))'),
 ('XC-104*(1-eo(u)),fl-(0,3)[n%4<2],False)','XC-225*(1-u)**1.15,fl-(0,3)[n%4<2],False)'),('def house_at(t):',LOB+'def house_at(t):'))
# 42. over the threshold: Cain goes ahead, he follows out of the lift in three whole drawings, stride, step, hand out; then the hands meet
CRO='''def cross(im,t,fl):
    s_=t-12.32 if t<12.40 else .08+(t-12.40)*2.1
    def f(q):
        if s_<.24: q=man(q,F("reakcijos",8),118,XC-10-34*min(1,s_/.10) if s_<.12 else XC-82,fl,True); return man(q,cainp(6),156,XC-24-110*s_/.12 if s_<.12 else CX[2]+92,fl)
        q=clip(q,26 if s_<.37 else 28,CX[2]+84,fl,half=True); k,x=(("reakcijos",16),XC-101) if s_<.37 else (("tarp",7),XC-120); return man(q,F(*k),152,x,fl,True)
    return inside(inwin(im,2,1,f),RY[1],f)
'''
block(42,('def cain_step(im,t,y):',CRO+'def cain_step(im,t,y):'),('    if 12.40<=t<14.0: ','    if 12.32<=t<12.60: return cross(im,t,fl)\n    if 12.40<=t<14.0: '),('(12.46,"away")','(12.32,"away")'))
# 43. the scan: in the beam he does not move at all; then the fright: hair up, a jump
block(43,('(n//2%2)*2 if (s_,p)==("reakcijos",1) and t<16.4 else 0','0'),('(15.02,("reakcijos",1,160)),','(15.02,("reakcijos",1,160)),(16.13,("reakcijos",5,160)),'),('    if 3.84<=t<4.04: u=','    if 16.13<=t<16.33: u=(t-16.13)/.20; return 16*4*u*(1-u)\n    if 3.84<=t<4.04: u='))
# 46. "Vote Cain!": the clearer take is 0.2 s longer, its bubble stays with it
block(46,('("Vote Cain!",12.62,13.92,','("Vote Cain!",12.62,14.05,'))
# 44. the theft in three held pictures: he reaches, he grabs, he has it. He stands BEHIND the desk (it is drawn over his legs, as it is over the robot); the light rim goes round the bag in his hands too
RIM='''
@S.once
def fkr(n):
    """the drawing with a 14 pixel margin and the series' light rim round the green bag, only outside the drawing itself"""
    p=np.pad(fk(n),((14,14),(14,14),(0,0))); a=p[...,3]; c=p[...,:3]/np.maximum(a[...,None],.05); g=((c[...,1]>c[...,2]+12)&(c[...,1]>c[...,0]+4)&(a>.6)).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k_,l,s_,_c=cv2.connectedComponentsWithStats(g)
    if k_<2 or s_[1:,4].max()<2500: return p
    j=1+int(s_[1:,4].argmax()); g=(l==j).astype(np.float32); d=cv2.GaussianBlur(cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))),(0,0),.8)*(1-a); return (p+np.dstack([d*196,d*214,d*190,d])).astype(np.float32)
def putk(im,n,x0,fl,k=1.,rot=0): h,w=fk(n).shape[:2]; return _stick(im,fkr(n),FKK*k,w/2+14,h+14,x0+w/2*FKK*k,fl,rot)
def theft(im,u):
    """he creeps in, reaches; the robot beeps, he freezes; it looks at him and shuts its eyes; he waves, grabs, has it, goes"""
    n=int(u*FPS+.01)//2; fl=b_(0)-5; X=CX[2]; y=RY[0]; here=u<GRAB
    if u<.24: return inside(im,y,lambda q: putk(q,11,XC-34-118*u/.24,fl-(n%2)*3,.97))
    def f(q):
        if u<.60: k=(n//3)%2; q=putk(q,11 if k==0 else 1,X+184-82*eo((u-.22)/.38),fl-k*3)
        elif u<1.92: return _paint(putk(_stick(q,LIT(),BK,600,812,BGX,BGY),13,X+69,fl),desk)  # his arm in front of the bag, his legs behind the desk;                REACHES: held, nothing moves but the robot's eyes
        elif u<GRAB: q=putk(q,2,X+96,fl,.97)
        elif u<2.72: q=putk(q,4,X+80,fl-round(7*(1-eo((u-GRAB)/.10))*-1))        # GRABS
        elif u<3.34: q=putk(q,8,X+92,fl-round(9*math.sin(math.pi*min(1,(u-2.72)/.16))))       # HAS IT
        else: v=(u-3.34)/.40; q=putk(q,18,X+98+92*v**1.2,fl-(n//2%2)*4)
        q=_paint(q,desk); return _stick(q,LIT(),BK,600,812,BGX,BGY) if here else q
    return inwin(im,2,0,f)
GRAB=2.14
'''
i=T.index("def putk("); j=T.index("def cutbox("); T=T[:i]+RIM.lstrip("\n")+T[j:]
i=T.index("        u=(t-17.02)/.72*4.10\n"); j=T.index("    if 17.74<=t<18.30: return (.6,.05,.05)")
T=T[:i]+'''        u=(t-17.02)/.72*3.80
        if u<.96: return (0,1,1)
        if u<1.28: return (0,1,1,int((u-.96)/.08)%2==0)
        if u<1.36: return (.5,1,1)
        if u<1.72: return (1,1,1)
        if u<1.80: return (1,.55,.55)
        if u<3.22: return (.6,.05,.05)
        if u<3.30: return (.9,.05,.45)
        if u<3.66: return (1,.05,1)
        return (.6,.05,.05)
'''+T[j:]
block(44,('bag_here=.44<=t<17.02+2.62*.72/4.10','bag_here=.44<=t<17.02+2.14*.72/3.80'),('im=theft(im,(t-17.02)/.72*4.10)','im=theft(im,(t-17.02)/.72*3.80)'))
# 45. the mirror: the camera goes into the little mirror in her hand; she low in the glass, he above her head, whole, with the bag; "Perfect." while he stands there; the camera goes back out of the same mirror into picture 0
MIR='''
MK,MROT,MX,MY=5.4,-12.,540.,745.; RL=21.24; SM=(842+(GC[0]-463)*.37,1925+(GC[1]-1780)*.37)       # the big mirror; the small one in the wide picture (R16 at .37)
MOUTH=[(0,""),(20.58,"P"),(20.74,"M"),(20.88,"P"),(21.0,"M"),(RL+.04,"M>R"),(RL+.07,"R"),(RL+.22,"R>F"),(RL+.25,"F"),(RL+.35,"F>E"),(RL+.38,"E"),(RL+.52,"E>C"),(RL+.55,"C"),(RL+.65,"C>E2"),(RL+.68,"E2"),(RL+.75,"E2>grin"),(RL+.78,"grin")]
HK=2.58; HF=722                                                    # the house in the glass: units to pixels; where its top floor lies
def refl9(t):
    """her face below with her eyes on her own lips; behind her the robot's room, he runs in, sees her, holds his breath, runs on"""
    if "r9" not in MB:
        b9=windows(BASE.copy(),17.66); c0=720.; MB["r9"]=cv2.warpAffine(cabin2(b9,RY[0]),np.float32([[-HK/Z,0,540+c0*HK],[0,HK/Z,HF-(b_(0)-5)*HK]]),(1080,1920),flags=cv2.INTER_CUBIC if HK>Z else cv2.INTER_AREA,borderValue=(104,52,24))*.93
    im=MB["r9"].copy(); u=t-MT; n=int(u*FPS+.01)//2
    if u<.74: k,x=(7,5)[n//2%2],120+420*(u-.10)/.64
    elif u<1.98: k,x=5,540
    else: k,x=(7,5)[n//2%2],540+760*(u-1.98)/.60
    h,w=fk(k).shape[:2]; s=FKK*HK*.98; im=_stick(im,fkr(k),s,w/2+14,h+14,x+(0 if k==5 else 12),HF-(0,7)[n//2%2]*(u<.74 or u>=1.98),z=1)
    nod=7*math.exp(-abs(t-RL-.12)*9); return at_(im,headm(at_time(MOUTH,t))[:,::-1],.78,(1080-473,563),540,1142+nod)
@S.once
def bigm(): return S.handmirror(MK)
def put_mirror(bg,R,e,fade=1.):
    """e 0: big, 1: exactly over the small mirror of the wide picture"""
    k=MK*(.37/MK)**e; w_=(MK-k)/(MK-.37); x=MX+(SM[0]-MX)*w_; y=MY+(SM[1]-MY)*w_; rot=MROT*(1-e); s=k/MK; gx,gy=(GC[0]-120)*MK,(GC[1]-380)*MK
    M=cv2.getRotationMatrix2D((gx,gy),rot,s); M[0,2]+=x-gx; M[1,2]+=y-gy; p=cv2.warpAffine(bigm(),M,(1080,1920),flags=cv2.INTER_AREA); im=bg*(1-p[...,3:])+p[...,:3]
    if fade<=0: return im
    m=np.zeros((1920,1080),np.uint8); cv2.ellipse(m,(int(MX),int(MY)),(int(GA*MK),int(GB*MK)),GT-MROT,0,360,1,-1); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]
    R=_paint(R.copy(),lambda c_:[(c_.move_to(MX+q,MY-560),c_.line_to(MX+q+t,MY-560),c_.line_to(MX+q+t-560,MY+560),c_.line_to(MX+q-560,MY+560),c_.close_path(),c_.set_source_rgba(1,1,1,.10),c_.fill()) for q,t in ((500,60),(600,26))],1); q=np.dstack([R*a,a]).astype(np.float32)
    if e>0: A=cv2.getRotationMatrix2D((MX,MY),rot-MROT,s); A[0,2]+=x-MX; A[1,2]+=y-MY; q=cv2.warpAffine(q,A,(1080,1920),flags=cv2.INTER_AREA)
    return im*(1-q[...,3:]*fade)+q[...,:3]*fade
def skyb():
    im=np.zeros((1920,1080,3),np.float32); im[:]=(64,36,20); return S.draw(im,lambda c:([(c.rectangle(*a),fill(c,(.10,.15,.28),0)) for a in ((-10,560,190,1500),(900,300,300,1700))],[(c.rectangle(*a,34,50),c.set_source_rgb(.62,.46,.22),c.fill()) for a in ((30,640),(110,800),(30,960),(960,420),(1020,600),(960,780),(1020,1180),(60,1260))]))
def near(W,e):
    """the wide picture W seen by the same camera that makes the mirror so big: it is fixed to the little mirror"""
    k=MK*(.37/MK)**e; w_=(MK-k)/(MK-.37); x=MX+(SM[0]-MX)*w_; y=MY+(SM[1]-MY)*w_; s=k/.37; return cv2.warpAffine(W,np.float32([[s,0,x-SM[0]*s],[0,s,y-SM[1]*s]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
IN_M=.30
def mirror(t):
    u=t-MT; E=LK.SEG[-1][2]
    if "sky" not in MB: MB["sky"]=skyb(); MB["w1"]=frame(int(round(LK.film(20.10-1e-4)*FPS))-1); MB["w0"]=frame(0)
    R=refl9(min(t,E))
    if u<IN_M: q=u/IN_M; e=1-es(q*.94+.06); a=cl((q-.55)/.40); return put_mirror(near(MB["w1"],e)*(1-a)+MB["sky"]*a,R,e,cl(q*2.2))
    if t>=E: k0=math.ceil((LK.film(E)-1e-4)*FPS); q=(round((t-E)*FPS+LK.film(E)*FPS)-k0+1)/(N-k0+1); e=q**3*(q*(6*q-15)+10); a=1-cl(q/.35); return put_mirror(near(MB["w0"],e)*(1-a)+MB["sky"]*a,R,e,cl((1-q)*2.2))
    im=put_mirror(MB["sky"],R,0)
    if RL-.03<=t<E-.12: im=bub(im,"Perfect.",40,1296,420,140,84,(462,1206))
    return im
'''
i=T.index("def mirror(t):"); j=T.index("# ---------- one picture"); T=T[:i]+MIR.lstrip("\n")+T[j:]
if os.environ.get("F"): T=T.replace("frame(int(round(LK.film(float(x))*FPS)))","frame(int(round(float(x)*FPS)))")
if __name__=="__main__": exec(compile(T,F,"exec"),{"__name__":"__main__","__file__":F})
