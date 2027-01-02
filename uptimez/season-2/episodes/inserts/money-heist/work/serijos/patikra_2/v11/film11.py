"""Going Up, the one redraw (2 Jan 2027) from the approved stills v10, its own clock in film seconds; drawings on twos.
   . /tmp/cv/env.sh; OW=540 python3 film11.py OUT.mkv a-b (frames) | python3 film11.py SHEET.png t,t,t [width]"""
import sys,os; A_=sys.argv[1:]; sys.argv=["x"]; sys.dont_write_bytecode=True; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_2/v10"]
import perziura_v10 as V; globals().update({k:v for k,v in V.__dict__.items() if k[:2]!="__"}); import subprocess
FPS=30; END=23.6; NF=int(round(END*FPS)); R=RY; OWD=int(os.environ.get("OW","540"))
# ---------- the car stands at X0=285 in all films
def car11(im):
    X0,Y0=285,1500; im=_paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for p in ("back","front"): im=_stick(im,S.don_car(p),.40,958,1010,X0,Y0)
    return im
V.car=car11
lin=lambda a,b,t:cl((t-a)/(b-a)); mix=lambda a,b,u:a+(b-a)*u
def sq(p,s):
    """squash of a whole figure on a contact (s: its height)"""
    x0,y0,x1,y1=box(p); q=p[y0:y1,x0:x1]; return cv2.resize(q,(q.shape[1],max(2,int(q.shape[0]*s))),interpolation=cv2.INTER_AREA)
def fig(im,p,h,x,y,flip=False,s=1.): return man(im,p,h,x,y,flip) if abs(s-1)<.005 else man(im,sq(p,s),h*s,x,y,flip)
def land(u,amp=20):
    """the lift has stopped: he is thrown up, comes down, his knees give, he stands: (height, squash)"""
    if u<0 or u>.42: return 0,1.
    if u<.24: q=u/.24; return amp*4*q*(1-q),1.
    return 0,(.93,.97,1.)[min(2,int((u-.24)/.067))]
def sad(im,k): im=im.copy(); s=win(im,1,4,1); p=S4(227)[:,::-1]; h,w=p.shape[:2]; o=im.copy(); im=_stick(im,p,.455,w/2,h,CX[1]+80,b_(4)-5); o[s]=im[s]; return o
def rooms(t,y,open_,done,extra=(),skip=()):
    """the house; done: what has already happened (otto sad, vale dark)"""
    sk=list(skip); ex=list(extra)
    if "vale" in done: sk.append((1,2))
    if "otto" in done: ex.append((1,4,"sad",sad,False))
    return house(t,y,open_,tuple(sk),tuple(ex))
def robo(bag_=True,e=(0,1,1),lean_=0,act=True): return ((2,0,(bag_,0,e,lean_),robw,act),)
def leaf(im,j,u):
    """the steel leaf slides over the opening, u 0 open .. 1 shut"""
    if u<=.02: return im
    w=(OX1-OX0)*u; y,f=R[j]+OT,b_(j)-3
    return _paint(im,lambda c:(c.rectangle(OX0,y,w,f-y),fill(c,(.20,.25,.36),0),c.rectangle(OX0+w-4,y,4,f-y),c.set_source_rgb(*INK),c.fill()))
def inl(im,y,f): return inside(im,y,lambda q:f(q,y+WH-2))
def lines(im,L,w=3.2): return _paint(im,lambda c:([(c.move_to(a,b_0),c.line_to(d,e)) for a,b_0,d,e in L],c.set_source_rgb(1,1,1),c.set_line_width(w),c.stroke()))
def nolamp(im): y_=int((R[1]+70)*Z); im[y_:y_+46*Z,750*Z:761*Z]=im[y_:y_+46*Z,739*Z:750*Z][:,::-1]     # the painted old lamp at the wall
# ================================================= 1. the top floor; Cain goes home; the lift goes for the next one            0-2.60
def s1(T,t):
    UP[0]=False; lift_a,lift_b=1.44,1.74; V_=(575,mix(-20,200,es(lin(1.44,1.80,T))),380)
    if T<.44:                                                                  # throw: out of his hand, against the robot's chest, it gives way, down
        im=house(.1,R[0],0,skip=((2,0),)); fl=(0,-3,-5,-3,-1,0,0)[min(6,max(0,int((t-.20)/.0667)+1))] if t>=.20 else 0
        im=inwin(im,2,0,lambda q:_paint(_stick(_paint(S.glow(q,2),floor_),rcell(5),69/(97*3.),153*3,119*3,CX[2]+RX_+fl,b_(0)-109),desk)); u=lin(0,.20,t); sh=(0,0,1,0)[min(3,int(t/.1))]
        xb,yb=mix(776,CX[2]+RX_+4,u),mix(R[0]+88,BGY-20,u)-16*4*u*(1-u); k=mix(.082,.061,u); rot=mix(-24,-7,u)
        if t>=.20: v=lin(.20,.38,t); xb=CX[2]+RX_+2+fl; yb=mix(BGY-20,BGY-15,v); rot=(-7,-3,0)[min(2,int(v*3))]
        im=through(im,0,lambda q:_stick(fig(q,cainp(5),150,XC+6-(4 if .06<t<.3 else 0),FL(0)),LIT(),k,600,600,xb,yb,rot))
        if t<.05: im=lines(im,[(812,R[0]+70,829,R[0]+71),(816,R[0]+84,833,R[0]+85)])
        elif t<.2: im=lines(im,[(xb+34,yb-10,xb+62,yb-15),(xb+36,yb+4,xb+60,yb+1)])
        elif t<.33: im=lines(im,[(CX[2]+78,R[0]+74,CX[2]+90,R[0]+66),(CX[2]+84,R[0]+90,CX[2]+98,R[0]+88)])
        return view(im,*V_)
    y=mix(R[0],R[1],ei(lin(lift_a,lift_b,T))*.5+es(lin(lift_a,lift_b,T))*.5) if T<2.12 else mix(R[1],R[4],ei(lin(2.16,2.66,T))); op=0 if T<1.38 else 1 if 1.80<=T<2.06 else None
    dx=mix(40,0,es(lin(.44,.58,t))) if t<.58 else 0; bd=robo(False) if t<.62 else robo(True)
    im=rooms(.7,y,op,(),bd,skip=((2,1),))
    if t<.62:                                                                  # he puts it down beside him: it slides, stops, is still
        im=inwin(im,2,0,lambda q:_stick(q,LIT(),BK,600,812,BGX-dx,BGY-(4 if t<.5 else 0)))
    if T>=1.80: s=win(im,2,1,1); im[s]=patch(2,1,"empty",lambda a,k:a,True); nolamp(im)
    if T<2.02:
        h,s=land(T-lift_b,14); n=10 if t<1.24 else 16 if t<1.84 else 6
        def f(q):
            if t<1.84: return fig(q,cainp(n),158,XC,y+WH-2-h,False,s)
            u=lin(1.84,2.04,t); return fig(q,cainp(6),158,mix(XC-10,CX[2]+104,u),FL(1)-(0,4)[int(t*15)%2])
        im=through(im,1,f) if T>=1.84 else inl(im,y,lambda q,fl:f(q))
    else:
        k=6 if t<2.12 else 4; x=mix(CX[2]+104,CX[2]+88,lin(2.02,2.12,t)); im=inwin(im,2,1,lambda q:fig(q,cainp(k),166,x,b_(1)-4,False,.95 if 2.12<=t<2.19 else 1.))
    if 1.38<=T<1.45: im=leaf(im,0,.5)
    if 2.06<=T<2.13: im=leaf(im,1,.5)
    if lift_a+.05<T<lift_b or 2.3<T: im=lift_lines(im,y,False)
    q=view(im,*V_); return say(q,"Guard this.",300,1190,600,165,100,(XC-14,b_(0)-8),V0) if .50<=T<1.38 else q
# ================================================= 2. the street door; he goes through the lobby into the lift            2.60-4.16
def s2(T,t):
    if T<3.66: return front((T-2.60)/1.06*DIN)
    UP[0]=True; im=rooms(3.3,R[4],None,(),skip=((1,4),)); n=int(t*15); u=lin(3.66,3.98,t); x=XC-225*(1-u)
    if u<.9:
        o=im.copy(); q=fig(im.copy(),F("reakcijos",16) if n%4<2 else F("tarp",2),150,x,b_(4)+12); im=o
        for a,b in ((608,674),(688,754)): s=(slice(int(1126*Z),int(1272*Z)),slice(int(a*Z),int(b*Z))); im[s]=o[s]*.25+q[s]*.75
    im=inl(im,R[4],lambda q,fl:fig(q,F("reakcijos",16) if t<3.98 else F("tarp",1),150,x if t<3.98 else XC,fl,t>=3.98,.95 if 3.98<=t<4.05 else 1.))
    return view(button(im,R[4],False),588,832,386)
# ================================================= 3. the dentist: two close shots, and back to him            4.16-6.34
VO,VT=(374,952,246),(741,972,236)
def ottow(o,x,lean_=0,s=1.,T=0): 
    im=rooms(3.9,R[4] if T<5.7 else R[3],None,(),skip=((1,4),)); k=S4(o)[:,::-1]
    def f(q): w=win(q,1,4,1); q[w]=PL[w]; k2=sq(k,s) if s!=1 else k; h_,w_=k2.shape[:2]; return _stick(q,k2,.455*(1 if s==1 else 1),w_/2,h_,CX[1]+x,b_(4)-5,lean_)
    return inwin(im,1,4,f)
def s3(T,t):
    UP[0]=True
    if T<4.94:                                                                  # he sees a patient; welcomes him; the drill
        o,x,l,s=(221,74,0,1.) if t<4.26 else (222,62,0,.96) if t<4.32 else (222,62,0,1.) if t<4.60 else (224,72,0,.96) if t<4.67 else (224,76,(0,1.2)[int(t*15)%2] if t>4.72 else 0,1.)
        im=ottow(o,x,l,s); q=view(im,*VO)
        return q
    if T<5.76:                                                                   # the thief, close: still, hair up, the button, the button, the button, up
        h=0; s=1.; on=False; hit=False
        if t<5.04: p,hh,x,fl_=F("tarp",1),150,XC,True
        elif t<5.26: u=lin(5.04,5.18,t); p,hh,x,fl_=F("reakcijos",5),150,XC-3,False; h=10*4*u*(1-u)
        else: p,hh,x,fl_=F("tarp",8),140,XC-5,False; k=int((t-5.26)/.0667+.01); hit=k%2==1; x=XC+(2 if hit else -5); on=k>=1
        up_=ei(lin(5.62,5.78,T)); y=R[4]-260*up_; im=rooms(3.9,y,None,(),skip=((1,4),))
        def f(q,fl): q=button(q,y,on) if p is not F("reakcijos",5) else q; return fig(q,p,hh,x,fl-h,fl_,s)
        im=inl(im,y,f); im=im if t>=5.26 else button(im,y,False)
        if hit and T<5.62: im=button_hit(im,y)
        if T>5.66: im=lift_lines(im,y,True)
        return view(im,*VT)
    o,x,s=(224,76,1.) if t<5.92 else (226,84,1.) if t<5.98 else (227,80,.95) if t<6.05 else (227,80,1.)    # nobody is there any more: the smile stays a moment, then he sinks
    return view(ottow(o,x,0,s,T),*VO)
# ================================================= 4. Mr. Mustard; the lift creeps on; Mr. Vale            6.34-10.90
def s4(T,t):
    UP[0]=True; a,b=6.34,6.48; c0,c1=7.62,8.16; d0=10.72
    y=mix(R[3]+120,R[3],eo(lin(a,b,T))) if T<c0 else mix(R[3],R[2],lin(c0,c1,T)+.035*math.sin(lin(c0,c1,T)*2*math.pi*5)) if T<c1 else R[2]
    V_=(405,mix(500,330,es(lin(c0,c1+.1,T))),560); st=mix(5.86,7.0,lin(6.34,7.5,t)) if T<c1 else 8.2; at=T<c0+.1
    must=214 if t<6.72 else 212 if t<7.36 else 213 if t<7.9 else 211
    done=("otto",); ex=((1,3,must,mus,T<8.0),(2,3,RUBS[int(t*30)//5%4] if T<8.0 else 0,tvf,T<8.0)); sk=()
    op=3 if b<=T<c0-.06 else 2 if T>=c1+.04 and T<10.62 else None; im=rooms(8.0 if T>=c1 else 6.9,y,op,done,ex,skip=((1,2),))
    if T>=c1:
        dark=t>=10.06; sh,n,x=("D",14,0) if t<8.66 else ("E",2,0) if t<8.94 else ("E",2,1) if t<9.02 else ("E",11,0) if t<9.86 else ("D",13,-8)
        im=inwin(im,1,2,val(sh,n,x=x))
        if dark: s=win(im,1,2,1); g_=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(g_*.6+im[s]*.4)*.10
        elif 9.99<=t: im=lines(im,[(CX[1]+147+a_*12,R[2]+104+e*17,CX[1]+147+a_*26,R[2]+104+e*26) for a_,e in ((0,-1),(.7,-.7),(-.7,-.7))])
    def f(q,fl):
        h,s=land(T-b,16); j=(int(t*30)//2%2)*2
        if T<c0:
            if t<6.72: return fig(q,F("tarp",4) if T<b+.06 else F("reakcijos",5),152,XC,fl-h,T<b+.06,s)
            return fig(q,F("reakcijos",12),138,XC,fl,True,.96 if t<6.79 else 1.)
        if T<c1+.05: return fig(q,F("reakcijos",12),138,XC+(1 if int(t*15)%4<2 else -1),fl,True)
        if t<8.38: return fig(q,F("tarp",4),150,XC,fl,True,.95 if t<8.27 else 1.)               # he sees that he is seen
        if t<8.46: return fig(q,F("reakcijos",15),156,XC,fl,True,.95)
        if t<10.26: return fig(q,F("reakcijos",15),156,XC,fl,True)                              # a statue, held: the dark comes, he still holds it
        return fig(q,F("reakcijos",14),152,XC,fl,True,.96 if t<10.33 else 1.)
    im=inl(im,y,f); q=view(im,*V_)
    if 6.72<=T<7.50: q=say(q,"Shh!",60,300,330,180,112,(506,866),V_)
    if 9.02<=T<9.96: q=say(q,"Not impressed.",70,1100,620,180,88,(CX[1]+70,b_(2)-10),V2)
    return q
def tvf(im,k): TVR[0]=k; return GU.who("tv",im,2,3)
# ================================================= 5. it drops, it flies; Cain            10.90-14.10
def s5(T,t):
    UP[0]=True; dr,up,ar=10.90,11.14,11.42; z=es(lin(10.94,11.46,T)); V_=(mix(405,575,z),mix(330,200,z),mix(560,380,z))
    y=mix(R[2],R[2]+70,ei(lin(dr,11.06,T))) if T<up else mix(R[2]+70,R[1],ei(lin(up,ar,T))*.5+es(lin(up,ar,T))*.5)
    go0,go1=13.90,14.16; 
    if T>=go0: y=mix(R[1],R[0],ei(lin(go0,go1,T))*.5+es(lin(go0,go1,T))*.5); V_=(575,mix(200,-20,es(lin(go0,go1+.06,T))),380)
    op=1 if ar+.04<=T<go0-.06 else None; home=T<11.66 or T>=13.74
    im=rooms(12.3 if T>=ar else 8.0,y,op,("otto","vale"),robo(True,(0,1,1),0,T>=14.06),skip=((2,1),)); s=win(im,2,1,5); im[s]=PL[s]
    y_=int((R[1]+70)*Z); im[y_:y_+46*Z,750*Z:761*Z]=im[y_:y_+46*Z,739*Z:750*Z][:,::-1]
    def dimk(im):
        if T<ar-.1 or T>=13.98: s=win(im,2,1,1); im[s]=im[s]*.50+np.float32((58,34,24))*.16
        return im
    def f(q):
        C=CX[2]; fl=FL(1); lf=y+WH-2
        if T<ar+.02:
            q=fig(q,cainp(16),166,C+88,fl); return q
        if t<11.66: return fig(q,cainp(11),166,C+88,fl,False,.95 if t<11.56 else 1.)                                  # a voter!
        if t<11.82: u=lin(11.66,11.82,t); q=fig(q,F("tarp",5),152,XC+8*u,lf,True); return fig(q,cainp(7),158,mix(C+104,XC-62,u),fl-(0,4)[int(t*15)%2])
        if t<11.92: q=fig(q,F("tarp",5),152,XC+10,lf,True,.97); return fig(q,cainp(7),158,XC-54,fl,False,.96)           # his hand is on him: both stop
        if t<12.14: u=lin(11.92,12.14,t); q=fig(q,F("reakcijos",8),118,mix(XC-8,C+172,u),fl,True); return fig(q,cainp(6),158,mix(XC-128,C+56,u),fl-(0,4)[int(t*15)%2])
        if t<12.28: q=clip(q,26,C+78,fl,half=True); return fig(q,F("tarp",5),152,C+148,fl,True,.95 if t<12.21 else 1.)
        if t<12.42: q=clip(q,28,C+78,fl,half=True); return fig(q,F("tarp",7),152,C+146,fl,True)
        if t<13.50: k=29+(t-12.42)*24; k=k if k<37 else 37+(k-37)%14; return clip(q,int(k),C+84,fl)
        k=int(min(60,54+max(0,t-13.50)*24)); cx_=C+96
        q=clip(q,k,cx_,fl,half=True)
        if t<13.60: return fig(q,F("reakcijos",4),150,C+150,fl)                                                       # free: he cannot believe it
        if t<13.78: u=lin(13.60,13.78,t); return fig(q,F("reakcijos",6),146,mix(C+176,XC-14,u),fl-(0,4)[int(t*15)%2])
        return fig(q,F("reakcijos",14),150,XC,lf,True,.95 if t<13.85 else 1.)
    def lift0(q,fl):
        if T<up: h=14*eo(lin(dr,11.02,T)) if T<11.06 else 14*(1-lin(11.06,11.14,T)); return fig(q,F("reakcijos",5),156,XC,fl-h)
        h,s=land(T-ar,18); return fig(q,F("tarp",12) if T<ar else F("tarp",4),150,XC,fl-h,True,s)
    if T<11.66: im=inwin(im,2,1,f); im=inl(im,y,lift0)
    elif T<go0-.04: im=through(im,1,f)
    else: im=inwin(im,2,1,lambda q:clip(q,60,CX[2]+96,FL(1),half=True)); im=inl(im,y,lambda q,fl:fig(q,F("tarp",12),150,XC,fl,True))
    im=dimk(im)
    if go0-.06<=T<go0: im=leaf(im,1,.5)
    if (dr+.04<T<11.06): im=lift_lines(im,y,False)
    if up+.06<T<ar or go0+.05<T<go1: im=lift_lines(im,y,True)
    q=view(im,*V_); return say(q,"Vote Cain!",60,1190,540,165,100,(CX[2]+46,b_(1)-6),V1) if 12.46<=T<13.66 else q
# ================================================= 6. the scan            14.16-16.30
def topr(T,im_t=15.,bag_=True,e=(0,1,1),lean_=0,op=0): UP[0]=True; return rooms(im_t,R[0],op,("otto","vale"),robo(bag_,e,lean_),())
def s6(T,t):
    im=topr(T,e=(.8,1,1) if T<15.42 else (0,1,1)); y=R[0]; b0,b1=14.44,15.34; be=b0<=T<b1
    def f(q,fl):
        h,s=land(T-14.16,18)
        if T<b0: return fig(q,F("tarp",4),150,XC,fl-h,True,s)
        if t<15.50: return fig(q,F("reakcijos",1),152,XC,fl,True)                       # in the beam nothing of him moves, and a moment longer
        if t<15.78: u=lin(15.50,15.66,t); return fig(q,F("reakcijos",5),158,XC,fl-16*4*u*(1-u),False,.95 if 15.66<=t<15.72 else 1.)
        return fig(q,F("reakcijos",13),150,XC,fl,True,.96 if t<15.85 else 1.)
    im=through(im,0,lambda q:f(q,y+WH-2))
    if be:
        v=.5-.5*math.cos(lin(b0,b1,T)*2*math.pi*1.5); yb=y+30+v*(WH-56)
        def beam(c): c.move_to(CX[2]+62,b_(0)-125); c.line_to(LX+LW-26,yb-24); c.line_to(LX+LW-26,yb+24); c.close_path(); c.set_source_rgba(.35,.95,1,.42); c.fill()
        def ln(c): beam(c); c.move_to(LX+20,yb); c.line_to(LX+LW-20,yb); c.set_source_rgba(.85,1,1,.95); c.set_line_width(6); c.stroke()
        o=im.copy(); q=_paint(im.copy(),ln); m=np.zeros(im.shape[:2],bool); m[win(im,2,0)]=1; m[int((y+OT+2)*Z):int((b_(0)-4)*Z),OX0*Z-12:IN_[2]*Z]=1; o[m]=q[m]; im=o
    q=view(im,*V0); return say(q,"Zero results.",60,1190,640,165,92,(CX[2]+46,b_(0)-8),V0) if 15.40<=T<16.44 else q
# ================================================= 7. the theft            16.30-20.00
def k3(q,dy=0,s=1.):
    """hands on the handles (nauji/filipe_k3): he stands behind the desk, the bag on it"""
    p=rimmed(NA+"filipe_k3.png"); return _paint(_stick(q,p,.222,86,418,CX[2]+64,b_(0)-5-DT+2-dy),desk)
def s7(T,t):
    X=CX[2]; fl=FL(0); n=int(t*15); G0=17.72                                             # G0: both hands on the handles
    e=(0,1,1) if t<17.10 else (.5,1,1) if t<17.17 else (1,1,1) if t<17.46 else (1,.55,.55) if t<17.53 else (.6,.05,.05) if t<18.74 else (.9,.05,.45) if t<18.80 else (1,.05,1) if t<19.10 else (.6,.05,.05)
    im=topr(T,bag_=t<G0,e=e,lean_=int(10*es(lin(17.53,17.66,t))) if t<18.5 else 0)
    def f(q):
        if t<16.66: return putk(q,(11,1)[n//2%2],mix(XC-30,X+120,lin(16.30,16.66,t)),fl-(0,3)[n%2],.97)
        if t<16.80: return putk(q,1,X+104,fl,.98)                                              # he stops short: is it looking?
        if t<16.87: return _paint(putk(q,13,X+78,fl),desk)
        if t<17.56: return _paint(putk(q,13,X+70,fl),desk)                                     # reaches, freezes; only its eyes move
        if t<G0: return putk(q,2,X+96,fl,.97)
        if t<18.04: return k3(q,(0,0,1,0,1)[min(4,int((t-G0)/.0667))])                     # it is heavy: he pulls, it does not come yet
        if t<18.40:                                                                            # it comes: near the desk, up, a little over, still
            k_=(.89,.95,1.02,1.)[min(3,int((t-18.04)/.0667))]; q=_paint(q,lambda c:(c.save(),c.translate(X+98,b_(0)-5-DT+4),c.scale(23,2.6),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.25,.12,.05,.55),c.fill())) ; p=fkr(4); h_,w_=p.shape[:2]; p=cv2.resize(p,(w_,int(h_*k_)),interpolation=cv2.INTER_AREA); return _paint(_stick(q,p,FKK,w_/2,p.shape[0],X+76+(w_/2-14)*FKK,fl),desk)      # his feet stay, he grows with the bag
        if t<19.14: d=(4,2,0)[min(2,int((t-18.40)/.0667))]; return _paint(putk(q,8,X+98-d,fl-d),desk)  # his
        if t<19.26: return putk(q,18,X+104,fl)
        if t<19.52: return putk(q,18 if n%4<2 else 5,mix(X+110,XC-44,lin(19.26,19.50,t)),fl-(0,3)[n%2])
        return putk(q,6,XC-42,y_+WH-2-(3 if t<19.59 else 0),.965)
    y_=R[0]; im=through(im,0,f); q=view(im,*V0); return say(q,"Perfetto.",470,330,440,165,96,(858,RY[0]+30),V0) if 19.56<=T<20.44 else q
# ================================================= 8. her mirror; he stays in the lift; down it goes            20.48-23.60
RL=21.66
MOU=[(0,""),(20.96,"P"),(21.10,"M"),(21.22,"P"),(21.34,"M"),(RL+.04,"M>R"),(RL+.07,"R"),(RL+.22,"R>F"),(RL+.25,"F"),(RL+.35,"F>E"),(RL+.38,"E"),(RL+.52,"E>C"),(RL+.55,"C"),(RL+.65,"C>E2"),(RL+.68,"E2"),(RL+.75,"E2>grin"),(RL+.78,"grin")]
GB_={}
def glass11(im,V_,m,ry,dy,rot=0.):
    if "m" not in GB_:
        gx,gy=(GC[0]-120)*MK,(GC[1]-380)*MK; GB_["s"]=skyb()
        pad=bigm(); M=cv2.getRotationMatrix2D((gx,gy),MROT,1.); M[0,2]+=540-gx; M[1,2]+=745-gy; GB_["m"]=cv2.warpAffine(pad,M,(1080,1920),flags=cv2.INTER_CUBIC); a=np.zeros((1920,1080),np.uint8); cv2.ellipse(a,(540,745),(int(GA*MK),int(GB*MK)),GT-MROT,0,360,1,-1); GB_["a"]=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.)[...,None]
    q=view(im,*V_); q=at_(q.astype(np.float32),headm(m)[:,::-1],.80,(1080-473,563),540,1150+ry); p=GB_["m"].clip(0,255); a=GB_["a"]
    L=np.dstack([p[...,:3]*(1-a)+q*a,p[...,3:]*(1-a)+a]).astype(np.float32)
    if dy: L=cv2.warpAffine(L,np.float32([[1,0,0],[0,1,dy]]),(1080,1920))
    return GB_["s"]*(1-L[...,3:])+L[...,:3]
def s8(T,t):
    g0,g1=RL+.06,RL+1.02; y=mix(R[0],R[0]+260,lin(g0,g1,T)**1.7); UP[0]=T<RL-.12; op=0 if T<RL-.12 else None
    im=rooms(17.66,y,op,("otto","vale"),robo(False,(.6,.05,.05)))
    def f(q,fl):
        if t<20.90: return putk(q,6,XC-42,fl,.965)                                     # he sees that she could see him
        if t<RL+.02: return putk(q,5,XC-45,fl-(3 if t<20.97 else 0),.97)            # finger on his lips, held
        return putk(q,8,XC-36,fl-(3 if t<RL+.09 else 0),.97)
    if T<g1: im=inl(im,y,f)
    if RL-.12<=T<RL-.05: im=leaf(im,0,.5)
    if g0+.2<T<g1: im=lift_lines(im,y,False)
    u=lin(20.48,20.70,T); dy=1500*(1-eo(u)) if u<1 else 0; nod=7*math.exp(-abs(T-RL-.12)*9); q=glass11(im,VM,at_time(MOU,T),nod,dy)
    return bub(q,"Perfect.",48,1272,400,138,88,(470,1206)) if RL-.03<=T<22.96 else q
SHOTS=[(0,s1),(2.60,s2),(4.16,s3),(6.34,s4),(10.90,s5),(14.16,s6),(16.30,s7),(20.48,s8)]
CUTS=[["virsus",0,2.6],["durys",2.6,3.6667],["vestibiulis",3.6667,4.1667],["Otto",4.1667,4.9333],["mygtukas",4.9333,5.7667],["Otto 2",5.7667,6.3333],["liftas",6.3333,20.4667],["veidrodis",20.4667,23.6]]
def frame(f):
    T=f/FPS+1e-4; t=(f//2*2)/FPS+1e-4; fn=[s for a,s in SHOTS if T>=a-1e-3][-1]; return np.clip(fn(T,t),0,255).astype(np.uint8)
if __name__=="__main__":
    if A_[0].endswith(".png"):
        w=int(A_[2]) if len(A_)>2 else 300; L=[]
        for x in A_[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(5,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        c=max(1,2400//w); L+=[L[0]*0]*(-len(L)%c); cv2.imwrite(A_[0],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])); sys.exit()
    a,b=(int(x) for x in A_[1].split("-")); oh=OWD*16//9; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","libx264","-qp","0","-preset","ultrafast",A_[0]],stdin=subprocess.PIPE)
    for f in range(a,min(b,NF)): p.stdin.write(cv2.resize(frame(f),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()
