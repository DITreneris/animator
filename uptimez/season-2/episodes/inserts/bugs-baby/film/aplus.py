import paths
exec(open(BB+'costume.py').read()); hx=SC.hx
FUR,SPOT,GOLD_,INK_=hx('e3a552'),hx('4b2a19'),hx('f6c23c'),kit.INK; LW=13
def smoothpoly(P,n=14):      # closed Catmull-Rom
    P=[np.float64(p) for p in P]; m=len(P); out=[]
    for i in range(m):
        a,b,c_,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(-a+3*b-3*c_+d)*t**3))
    return np.array(out)
def furry(c,P,seed=1,amp=20,step=46,col=FUR,spots=()):
    Q=smoothpoly(P); seg=np.r_[0,np.cumsum(np.hypot(*np.diff(np.vstack([Q,Q[:1]]),axis=0).T))]; L=seg[-1]; n=int(L/step); R_=np.vstack([Q,Q[:1]]); area=np.sum(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]); s=1 if area>0 else -1; r=random.Random(seed)
    at=lambda d:np.array([np.interp(d%L,seg,R_[:,0]),np.interp(d%L,seg,R_[:,1])]); c.new_path(); c.move_to(*at(0))
    for i in range(n):          # each tuft: a curved lick, out and back
        d0,d1=i*L/n,(i+1)*L/n; p0,p1=at(d0),at(d1); t=(at(d0+step*.7)-p0); t/=np.hypot(*t)+1e-6; nn=np.array([t[1],-t[0]])*s; tip=p0+(p1-p0)*.78+nn*amp*r.uniform(.75,1.2); q=p0+(p1-p0)*.25+nn*amp*.75; c.curve_to(*q,*(q*.4+tip*.6),*tip); c.line_to(*p1)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path()
    for x,y,w,h,a in spots: c.save(); c.translate(x,y); c.rotate(a); c.scale(w,h); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*SPOT); c.fill()
    c.restore(); c.new_path(); c.move_to(*at(0)); r=random.Random(seed)
    for i in range(n):
        d0,d1=i*L/n,(i+1)*L/n; p0,p1=at(d0),at(d1); t=(at(d0+step*.7)-p0); t/=np.hypot(*t)+1e-6; nn=np.array([t[1],-t[0]])*s; tip=p0+(p1-p0)*.78+nn*amp*r.uniform(.75,1.2); q=p0+(p1-p0)*.25+nn*amp*.75; c.curve_to(*q,*(q*.4+tip*.6),*tip); c.line_to(*p1)
    c.close_path(); c.set_source_rgb(*INK_); c.set_line_width(LW); c.set_line_join(1); c.stroke()
def sneaker(c,x,y,sg):
    c.save(); c.translate(x,y); c.scale(sg,1); c.new_path(); c.move_to(-62,-16); c.curve_to(-70,-80,-62,-112,-48,-118); c.line_to(42,-118); c.curve_to(52,-84,92,-72,128,-62); c.curve_to(160,-52,164,-30,160,-16); c.close_path(); c.set_source_rgb(.98,.98,.96); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(LW); c.set_line_join(1); c.stroke()
    [(c.move_to(-34+i*30,-104),c.line_to(-34+i*30,-36),c.set_source_rgb(*GOLD_),c.set_line_width(13),c.stroke()) for i in range(2)]; SC.rr(c,-76,-28,246,34,15); c.set_source_rgb(*GOLD_); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(LW); c.stroke()
    for i in range(3): c.move_to(48+i*20,-84+i*9); c.line_to(62+i*20,-104+i*10); c.set_source_rgb(*INK_); c.set_line_width(8); c.set_line_cap(1); c.stroke()
    c.restore()
def aplus(face=89,shades=True,legs=True,cable=True):
    l=low(); a=np.array(l).astype(int); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w]; lav=(a[...,2]-a[...,0]>8)&(a[...,0]>165)&(a[...,2]<235)&(((xx>193)&(yy<115))|((xx>150)&(yy<118)&(yy>85)&(xx>172))|((xx<100)&(yy>120))); l2=np.array(l); l2[lav,3]=0
    A=np.array(faced(Image.fromarray(l2),face)).astype(np.float32); hh,ww=A.shape[:2]; Y_,X_=np.mgrid[:hh,:ww]; al=smooth(A[...,3]>127,3.5); R_,G_,B_=A[...,0],A[...,1],A[...,2]; lum=(R_+G_+B_)/3
    navy=(B_-R_>18)&(lum<110); pale=(lum>205)&(R_-B_<34); grey=(abs(R_-B_)<30)&(lum>110)&(lum<206)
    skin=(R_-B_>38)&(R_>150)
    def blob(sk,box):        # a hand and what it holds, with its own outline
        m=np.zeros((hh,ww),np.uint8); cv2.fillPoly(m,[np.int32(box)],1); return m>0
    L_=blob(skin,[(270,520),(330,385),(420,310),(510,340),(545,430),(520,510),(455,600),(445,655),(340,705),(275,756),(205,725),(195,590)])&~navy&~pale; L_=cv2.morphologyEx(L_.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0
    Rh=blob(skin,[(960,640),(1000,505),(1070,495),(1228,540),(1228,770),(1140,820),(1010,800),(960,740)])&~pale
    head=((((X_-548)/300.)**2+((Y_-250)/262.)**2)<1)&(Y_<512)|((X_>770)&(Y_<420)); shirtm=(X_>470)&(X_<632)&(Y_>470)&(Y_<1186)
    def layer(m,z=2.): q=smooth(m,z)*al; s_=np.ascontiguousarray(np.dstack([A[...,2::-1]*q[...,None],q[...,None]*255]).clip(0,255).astype(np.uint8)); return cairo.ImageSurface.create_for_data(s_,cairo.FORMAT_ARGB32,ww,hh),s_
    Wd,Hh=ww+360,1900; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,Wd,Hh); c=cairo.Context(S); c.translate(180,PAD)
    lay_=lambda q:(c.set_source_surface(q[0],0,0),c.paint())
    if legs:
        q=LEGS.resize((int(LEGS.width*1.74),int(LEGS.height*1.74)),Image.LANCZOS); q=q.crop((0,0,q.width,int(228*1.74))); s,_=srf(q); c.set_source_surface(s,555-206*1.74,1176); c.paint(); sneaker(c,440,1640,-1); sneaker(c,686,1640,1)
    # the coat's back, seen between the legs, then the shirt and trousers' top, then the head
    furry(c,[(330,560),(780,540),(905,1000),(925,1330),(560,1290),(200,1340),(215,1000)],7,18,50,hx('b97a34')) if legs else furry(c,[(330,560),(780,540),(900,1000),(900,1200),(560,1220),(215,1200),(215,1000)],7,18,50,hx('b97a34'))
    if legs: s,_=srf(q); c.save(); c.rectangle(0,1176,1300,600); c.clip(); c.set_source_surface(s,555-206*1.74,1176); c.paint(); c.restore(); sneaker(c,440,1640,-1); sneaker(c,686,1640,1)
    sm=layer(shirtm); lay_(sm); hem=1345 if legs else 1215
    r=random.Random(2); sp=lambda L:[(x,y,z,z*.66,r.uniform(0,3)) for x,y,z in L]
    # right sleeve (his left), body panels, left sleeve
    furry(c,[(655,520),(760,540),(850,690),(905,735),(1000,690),(1040,765),(1000,840),(870,905),(770,890),(690,760)],3,17,44,FUR,sp([(745,610,30),(800,760,33),(880,830,30),(955,765,24)]))
    furry(c,[(636,520),(730,505),(800,600),(815,900),(890,hem-10),(780,hem+20),(650,hem),(642,900)],4,19,48,FUR,sp([(735,960,34),(690,1110,30),(800,1130,36),(745,1270,34),(700,820,26),(840,1290,28)]))
    furry(c,[(474,520),(372,520),(300,640),(292,900),(222,hem-10),(330,hem+20),(452,hem),(468,900)],5,19,48,FUR,sp([(365,900,33),(410,1060,30),(300,1110,36),(365,1240,34),(262,1285,28),(415,760,24)]))
    furry(c,[(395,560),(318,600),(210,760),(150,850),(190,940),(300,930),(385,850),(420,720)],6,17,44,FUR,sp([(235,850,34),(330,800,30),(330,690,26)]))
    lay_(layer(head))
    c.move_to(425,22); c.curve_to(490,-22,600,-26,672,14); c.line_to(672,40); c.line_to(425,44); c.close_path(); c.set_source_rgb(*(np.array(low().getpixel((150,8))[:3])/255.)); c.fill(); c.move_to(425,18); c.curve_to(490,-24,600,-28,672,12); c.set_source_rgb(*INK_); c.set_line_width(LW); c.set_line_cap(1); c.stroke()
    q2=CURL.resize((int(CURL.width*1.74),int(CURL.height*1.74)),Image.LANCZOS); s,_=srf(q2); c.set_source_surface(s,520,-160); c.paint()
    # the fur collar, up to the neck on both sides
    furry(c,[(640,480),(720,470),(775,540),(740,640),(668,760),(640,640)],8,15,40,FUR,sp([(712,560,22)])); furry(c,[(456,480),(385,475),(335,545),(365,640),(430,760),(458,640)],9,15,40,FUR,sp([(392,600,20)]))
    # one thick chain from the neck, its medal on a ring; the ketchup under it stays free
    B=[(470,505),(476,640),(505,700),(548,712),(592,700),(622,640),(628,505)]; Q=np.array([(np.interp(t,np.linspace(0,1,len(B)),[p[0] for p in B]),np.interp(t,np.linspace(0,1,len(B)),[p[1] for p in B])) for t in np.linspace(0,1,200)]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; n=13
    for i in range(n+1):
        u0=d[-1]*i/n; x,y=np.interp(u0,d,Q[:,0]),np.interp(u0,d,Q[:,1]); x2,y2=np.interp(min(d[-1],u0+4),d,Q[:,0]),np.interp(min(d[-1],u0+4),d,Q[:,1]); an=math.atan2(y2-y,x2-x) if u0<d[-1]-4 else -math.pi/2
        c.save(); c.translate(x,y); c.rotate(an); c.scale(34,24 if i%2 else 17); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*GOLD_); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(9); c.stroke()
        if i%2: c.save(); c.translate(x,y); c.rotate(an); c.scale(14,7); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('b77d14')); c.fill()
    c.new_sub_path(); c.arc(548,734,17,0,7); c.set_source_rgb(*GOLD_); c.set_line_width(11); c.stroke_preserve(); c.set_line_width(3); c.set_source_rgb(*INK_); c.stroke()
    c.new_sub_path(); c.arc(548,806,64,0,7); c.set_source_rgb(*GOLD_); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(LW); c.stroke(); SC.text(c,'U',548,802,98,INK_)
    if cable: c.move_to(250,722); c.curve_to(215,900,60,1150,70,1400); c.curve_to(76,1560,20,1640,-60,1760); c.set_source_rgb(*INK_); c.set_line_width(12); c.set_line_cap(0); c.stroke()
    lay_(layer(L_)); lay_(layer(Rh))
    if shades: loc(c,549,272,2.78,BL.shades_local)
    S.flush(); return S
def layA(c,S,x,feet,k): c.save(); c.translate(x,feet); c.scale(k,k); c.set_source_surface(S,-(555+180),-(1646+PAD)); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
