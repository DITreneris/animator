"""PAYDAY: the loading corner. A pushes a box onto the stack, B takes it, carries it over, tips it in; the shredder bites. Hands: Gemini sheet rankos_1 (12-23)."""
import payday_paths as PTH
import floors3 as F3
from floors3 import *
import motion_test3 as MT
R=MT.R;E=MT.E;keys=MT.keys
_a=cv2.imread(PTH.ART+'/rankos_1.jpg');PX=_a.shape[0]/2048*5.4                 # source pixels per cell unit
def _cut(i):
    H=_a.shape[0]//2;m_=int(H*.012);y,x=(i//2)*H,(i%2)*H;a=_a[y:y+H,x:x+H].copy();h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(int)
    skin=((h[...,0]<22)|(h[...,0]>172))&(h[...,1]>35)&(h[...,2]>165)
    cuff=(h[...,0]>98)&(h[...,0]<118)&(h[...,1]>120)&(h[...,2]>85)&(h[...,2]<140)
    core=cv2.morphologyEx((skin|cuff).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)));core[:m_]=0;core[:,:m_]=0;core[-m_:]=0;core[:,-m_:]=0
    j=cv2.morphologyEx(core,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));n,l,st,_=cv2.connectedComponentsWithStats(j);big=(l==1+np.argmax(st[1:,4]))
    g=int(2.9*PX);d=cv2.dilate((core.astype(bool)&big).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*g+1,2*g+1))).astype(bool);ink=h[...,2]<120
    m=(d&(ink&~((h[...,1]>120)&(h[...,0]>40)&(h[...,2]>85))|(core.astype(bool)&big))).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))
    green=(h[...,0]>45)&(h[...,0]<75)&(h[...,1]>120)&(h[...,2]>90);m[green]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)));return GM.surf(np.dstack([a,cv2.GaussianBlur(m*255,(0,0),.9)]))
HS={'grab':(_cut(0),(166.9,116.2)),'carry':(_cut(1),(144.7,115.2)),'drop':(_cut(2),(138.4,78.3)),'empty':(_cut(3),(138.8,94.))}   # the cut, the cuff's far edge (cell units)
Z=.95
OFF={'grab':((166.9-64)*Z,(116.2-112)*Z),'carry':((144.7-82)*Z,(115.2-106)*Z)}                                                  # cuff from the box's lower middle
def hand(k,pose,x,y,sh,ang=0.):
    """the cuff's far edge at (x, y); the sleeve runs from it to the shoulder sh, off the building, with a soft elbow"""
    c=k.c;s,a=HS[pose];n=14;q0=.34*.0;d0=(.28 if pose=='drop' else 0)
    P=[]
    L=max(60,sh[0]-x);p1=(x+L*.42,y+(sh[1]-y)*.10-(L*.42*math.tan(d0)*.5 if d0 else 0)+10)
    for i in range(n+1):
        u=i/n;X=(1-u)**2*x+2*u*(1-u)*p1[0]+u*u*sh[0];Y=(1-u)**2*y+2*u*(1-u)*p1[1]+u*u*sh[1];tx=2*(1-u)*(p1[0]-x)+2*u*(sh[0]-p1[0]);ty=2*(1-u)*(p1[1]-y)+2*u*(sh[1]-p1[1]);l=math.hypot(tx,ty);w=16.5+7*u;P.append((X-6*(1-u),Y,-ty/l*w,tx/l*w))
    c.new_path();[c.line_to(a_+c_,b_+d_) for a_,b_,c_,d_ in P];[c.line_to(a_-c_,b_-d_) for a_,b_,c_,d_ in reversed(P)];c.close_path();c.set_source_rgb(.25,.42,.62);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.5);c.set_line_join(1);c.stroke()
    c.save();c.translate(x,y);c.rotate(ang);c.scale(Z/PX,Z/PX);c.set_source_surface(s,-a[0]*PX,-a[1]*PX);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
def carton(k,x,y,v=0,ang=0.,sx=1.,sy=1.):
    """a cardboard box with a lid and a side, its front's lower middle at (x, y); three kinds"""
    c=k.c;q=((1.,1.,1.),(.93,.92,.90),(1.05,1.04,1.00))[v%3];C=lambda a,b,d:(min(1,a*q[0]),min(1,b*q[1]),min(1,d*q[2]))
    c.save();c.translate(x,y);c.rotate(ang);c.scale(Z*sx,Z*sy)
    cut(k,[(-44,-66),(-32,-80),(56,-80),(44,-66)],C(.84,.68,.47),shadow=False,lw=2.4);cut(k,[(44,-66),(56,-80),(56,-14),(44,0)],C(.60,.45,.29),shadow=False,lw=2.4);rect(k,-44,-66,88,66,C(.74,.57,.38),1960+v,shadow=False,lw=2.4)
    T=(.88,.77,.57)
    if v%3!=2:
        w=(7,5)[v%3];cut(k,[(-w,-66),(-w+12,-80),(w+12,-80),(w,-66)],T,shadow=False,lw=1.2);cut(k,[(-w,-66),(w,-66),(w,-44),(w*.4,-47),(-w*.3,-43),(-w,-46)],T,shadow=False,lw=1.2)
    if v%3==1:rect(k,14,-30,22,18,(.97,.96,.92),1967,shadow=False,lw=1.4);[fill(c,17,-26+i*5,16-5*(i==2),2,(.35,.33,.32)) for i in range(3)]
    if v%3==2:
        cut(k,[(-44,-40),(44,-40),(44,-30),(-44,-30)],T,shadow=False,lw=1.2)
        for X in(-34,-24):cut(k,[(X,-9),(X,-17),(X-3.5,-17),(X+1.5,-24),(X+6.5,-17),(X+3,-17),(X+3,-9)],(.30,.22,.16),shadow=False,lw=.6)
    c.set_source_rgb(*INK);c.restore()
HX=838
PTS=[(786,FLOOR[2]-70),(752,FLOOR[2]-70),(752,2*FH+18),(392,2*FH+18),(392,2*FH+36)]
def lump(k,s):
    """a swallowed box runs up the pipe to the press; s = 0..1 along it. Not drawn where the lift shaft stands in front."""
    c=k.c;D=[0]
    for a,b in zip(PTS,PTS[1:]):D.append(D[-1]+math.dist(a,b))
    def at(d):
        d=max(0,min(D[-1],d))
        for i in range(len(D)-1):
            if d<=D[i+1]:u=(d-D[i])/(D[i+1]-D[i]);a,b=PTS[i],PTS[i+1];return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u
    d0=s*D[-1];sm=lambda d:tuple(sum(at(d+q)[j] for q in(-15,-10,-5,0,5,10,15))/7 for j in(0,1));L_=[];R_=[];C_=[]
    pop=1+.14*math.sin(s*46)
    for i in range(61):
        d=d0-54+i*1.8
        if not 0<=d<=D[-1]:continue
        p=sm(d);a,b=sm(d-2),sm(d+2);l=math.dist(a,b) or 1;n=(-(b[1]-a[1])/l,(b[0]-a[0])/l);e=math.exp(-(abs(d-d0)/27)**3.4);w=9.4+13*pop*e;L_.append((p[0]+n[0]*w,p[1]+n[1]*w));R_.append((p[0]-n[0]*w,p[1]-n[1]*w));C_.append((p,n,e))
    if len(L_)<3:return
    c.save();c.rectangle(0,2*FH,SH0,FH);c.rectangle(SH1,2*FH,WW-SH1,FH);c.clip()
    c.new_path();[c.line_to(*p) for p in L_];[c.line_to(*p) for p in reversed(R_)];c.close_path();c.set_source_rgb(.70,.77,.84);c.fill();c.set_line_join(1);c.set_source_rgb(*INK);c.set_line_width(3)
    for q in(L_,R_):c.new_path();[c.line_to(*p) for p in q];c.stroke()
    hi=[(p[0]+n[0]*9*e,p[1]+n[1]*9*e) for p,n,e in C_ if e>.55]
    if len(hi)>2:c.set_line_cap(1);c.set_source_rgb(.95,.98,1);c.set_line_width(5);c.new_path();[c.line_to(*p) for p in hi];c.stroke();c.set_line_cap(0)
    c.restore()
RUN=1.10
def arrive(t,P):
    """seconds since the last lump reached the press"""
    return (t-(.93*P+RUN))%P
def muff(k):rect(k,374,2*FH+22,36,13,(.52,.57,.63),1990,shadow=False,lw=2.4)
def teeth(k,fl,o,run):
    c=k.c;fill(c,806,fl-104,64,34,(.10,.13,.17));c.save();c.rectangle(806,fl-104,64,34);c.clip()
    for i in range(-1,8):
        a=806+i*10+(run%1)*10;b=806+i*10-(run%1)*10+10
        cut(k,[(a,fl-105),(a+10,fl-105),(a+5,fl-90+3*o)],(.78,.80,.82),shadow=False,lw=1.2);cut(k,[(b,fl-69),(b+10,fl-69),(b+5,fl-84-3*o)],(.78,.80,.82),shadow=False,lw=1.2)
    c.restore();c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(806,fl-104,64,34);c.stroke()
GRAB,LIFTQ,OVER,REL,BITE,GONE=.40,.47,.68,.72,.795,.985
def corner(k,t,P,hopf,fl):
    """t = film time; one box per P seconds"""
    c=k.c;n=int(math.floor(t/P+1e-9));q=t/P-n;v=n%3;S1=(1130,fl-236);S2=(1130,fl-58);SX,SY=948,fl-63
    c.save();c.rectangle(0,2*FH,WW,FH);c.clip()
    # ---- the box in the hopper
    ch=(q-BITE)/(GONE-BITE);chew=0<ch<1;jig=math.sin(t*70)*(1 if chew else 0)
    if REL<=q<GONE:
        u=(q-REL)*P;y0=fl-206;yw=fl-168;y=min(yw,y0+900*u*u);an=-.13*min(1,u/.10)*(1-min(1,max(0,ch)*3));sx=sy=1.
        if ch>0:b=R(ch,.10,.34)*.34+R(ch,.42,.66)*.33+R(ch,.74,1.)*.40;y=yw+84*b;sx=1-.30*R(ch,0,.25)-.10*b;sy=1+.10*math.sin(math.pi*min(1,ch*4))-.10*b
        c.save();c.rectangle(700,2*FH,340,fl-2*FH-140);c.clip();carton(k,HX+1.6*jig,y,v,an,sx,sy);c.restore()
    # ---- the lump: the swallowed box on its way to the press
    ul=((q-.93)%1)*P
    if ul<RUN:lump(k,ul/RUN)
    # ---- the machine
    c.save();c.translate(1.3*jig,-hopf(.05,7));cut(k,[(778,fl-182),(898,fl-182),(872,fl-122),(804,fl-122)],(.80,.24,.18),shadow=False,lw=2.6);rect(k,790,fl-122,96,108,(.42,.50,.53),1971,shadow=False,lw=2.6);rect(k,782,fl-14,112,14,(.28,.31,.35),1972,shadow=False,lw=2.2)
    teeth(k,fl,(.5+.5*math.sin(t*26)) if chew else 0,(max(0,min(1,ch))*5))
    c.set_source_rgb(*((1.,.82,.28) if chew else (.72,.55,.16)));c.new_path();c.arc(838,fl-42,13,0,7);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2);c.stroke();c.restore()
    # ---- scraps: each is thrown out by a bite and falls
    uc=((q-BITE)%1)*P
    for i,(vx,vy,d) in enumerate(((-95,250,.03),(70,290,.06),(-60,310,.17),(105,235,.20),(-120,215,.31),(40,300,.33))):
        w=uc-d
        if 0<w<1.2:
            X=HX+vx*w*.62+(-20 if vx<0 else 20);h=186+1.35*vy*w-820*w*w;g=5
            if h<g:h=g;
            a=max(0,min(1,(1.2-w)/.18));c.push_group();c.translate(X,fl-h);c.rotate(i+min(w,.9)*9);rect(k,-8,-4,16,8,(.80,.64,.44),1980+i,shadow=False,lw=1.5);c.pop_group_to_source();c.paint_with_alpha(a)
    # ---- the stack: a box on the floor, the next one comes onto it
    carton(k,SX,fl-hopf(.04,10),2)
    if q<LIFTQ:bx=SX+(1118-SX)*(1-R(q,.02,.20));carton(k,bx,SY-hopf(.04,10),v)
    if q<.36:                                                             # the lower worker pushes it on and goes
        if q<.24:x,y,p=bx+OFF['carry'][0]+16*R(q,.20,.24),SY+OFF['carry'][1],'carry' if q<.215 else 'grab'
        else:x,y,p=bx+OFF['grab'][0]+190*R(q,.24,.36),SY+OFF['grab'][1]-4*R(q,.24,.30),'grab' if q<.265 else 'empty'
        if p=='grab' and q<.24:x=bx+OFF['grab'][0]-14
        hand(k,p,x,y,S2)
    # ---- the upper worker
    bxy=None
    if LIFTQ<=q<REL:
        bxy=keys(q,[(LIFTQ,(SX,SY)),(LIFTQ+.075,(SX-4,fl-192)),(OVER,(HX,fl-214)),(REL,(HX,fl-206))]);sw=.05*math.sin(math.pi*R(q,LIFTQ+.05,OVER))-.05*R(q,OVER,REL)
        carton(k,*bxy,v,sw)
    idle=(1165,fl-222)
    if q<GRAB+.03:x,y=keys(q,[(.22,idle),(.33,(1072,fl-150)),(GRAB,(SX+OFF['grab'][0],SY+OFF['grab'][1])),(1,(SX+OFF['grab'][0],SY+OFF['grab'][1]))]);p='empty' if q<.355 else 'grab'
    elif q<LIFTQ:w=R(q,GRAB+.03,LIFTQ);x=SX+OFF['grab'][0]+(OFF['carry'][0]-OFF['grab'][0])*w;y=SY+OFF['grab'][1]+(OFF['carry'][1]-OFF['grab'][1])*w;p='grab' if w<.55 else 'carry'
    elif q<REL:x,y=bxy[0]+OFF['carry'][0],bxy[1]+OFF['carry'][1];p='carry'
    else:
        a0=(HX+OFF['carry'][0],fl-206+OFF['carry'][1]);x,y=keys(q,[(REL,(a0[0]+4,a0[1]-10)),(REL+.05,(a0[0]+18,a0[1]-20)),(.81,(a0[0]+20,a0[1]-22)),(.97,idle)]);p='drop' if q<.845 else 'empty'
    hand(k,p,x,y,S1,(.10*R(q,REL,REL+.03)*-1 if p=='drop' else 0))
    c.restore()
