"""Going Up, the one fix (juosteles.md): four places drawn anew, spliced into film11; every bubble pops.
   . /tmp/cv/env.sh; python3 film12.py juostos        strips + json     |  frame(f): picture f of the new film, N12 pictures  |  python3 film12.py OUT.mkv a-b"""
import sys,os; B_=sys.argv[1:]; sys.argv=["x"]; sys.dont_write_bytecode=True; S_="/home/claude/ag/heist/serijos/"; sys.path[:0]=[S_+"patikra_2/v11",S_+"bendri",S_+"bendri/v2"]
import film11 as E; from film11 import *; _stick,_paint=E._stick,E._paint; import burbulas_pop as BP,daiktai_v2 as D2,inspect,json
# ---------- the robot's screen eyes may look down too (dy, in its drawing's pixels)
_t=E.V.P.T; i=_t.index("def eyes("); _e=_t[i:_t.index("\ndef ",i+5)]; _n=_e.count("640")
_e=_e.replace("red=False):","red=False,dy=0):",1).replace("round(r,2),red)","round(r,2),red,dy)").replace("640","(640+dy)").replace("604","(604+dy)").replace("858","(858+dy*.5)"); exec(_e,g); assert _n>=3
DOWN=(.80,1,1,False,62); SHUT=(0,.05,.05); HALF=(0,.5,.5)
# ---------- every bubble pops: its first frame in film11's seconds
ENT={"Guard this.":.50,"Shh!":6.72,"Not impressed.":9.02,"Vote Cain!":12.46,"Zero results.":15.40,"Perfetto.":19.56,"Perfect.":RL-.03}; NOW=[0.]; _b=E.bub
def bubp(im,t,x,y,w,h,size,tip,n=None):
    n=int((NOW[0]-ENT[t])*FPS+.02) if n is None else n
    if n>=len(BP.SCALES)-1: return _b(im,t,x,y,w,h,size,tip)
    return BP.on(im,BP.pop(BP.layer_of(lambda q:_b(q,t,x,y,w,h,size,tip),1920,1080),tip,n))
E.bub=E.V.bub=bubp
def sayp(q,t,x,y,w,h,size,tip,V_,n): k=1080/V_[2]; return bubp(q,t,x,y,w,h,size,((tip[0]-V_[0])*k,(tip[1]-V_[1])*k),n)
n_=lambda u:int(u*FPS+.02); tw=lambda u:(n_(u)//2*2)/FPS+1e-4
# ================================================= 1. "Guard this.": the robot blinks and looks at what it has to guard          .60-1.38 -> .567 (the bubble and the bag's slide begin in film11, .50)
def p1(u):
    t=tw(u); e=(0,1,1) if t<.06 else HALF if t<.13 else SHUT if t<.20 else HALF if t<.26 else DOWN; UP[0]=False
    im=rooms(.7,R[0],0,(),robo(True,e),skip=((2,1),)); im=inl(im,R[0],lambda q,fl:fig(q,cainp(10 if t<.46 else 16),158,XC,fl)); return sayp(view(im,*V0),"Guard this.",300,1190,600,165,100,(XC-14,b_(0)-8),V0,n_(u)+3)
# ================================================= 2. "Not impressed.", click, dark with the last sound          9.02-10.06 -> .80
def p2(u):
    t=tw(u); UP[0]=True; im=rooms(8.0,R[2],2,("otto",),((1,3,211,mus,False),(2,3,0,tvf,False)),skip=((1,2),)); im=inwin(im,1,2,val(*(("E",11) if t<.46 else ("D",13)),x=0 if t<.46 else -8))
    if t>=.73: im=lines(im,[(CX[1]+147+a_*12,R[2]+104+e*17,CX[1]+147+a_*26,R[2]+104+e*26) for a_,e in ((0,-1),(.7,-.7),(-.7,-.7))])
    im=inl(im,R[2],lambda q,fl:fig(q,F("reakcijos",15),156,XC,fl,True)); return sayp(view(im,405,330,560),"Not impressed.",70,1100,620,180,88,(CX[1]+70,b_(2)-10),V2,n_(u))
# ================================================= 3. the theft: close on the bag and his hands; back, and he has it          17.72-18.40 -> .80
CU=(634,221,94)                                                 # x0, y0, width of the close shot
@S.once
def k3f():
    """nauji/filipe_k3 (both hands on the handles, he strains) turned round, so that he stands on the side he came from; the sticker, which would read backwards, is the shared one again"""
    p=nkey(NA+"filipe_k3.png")[:,::-1].copy(); s=D2.sticker(.262); a=s[...,3:]; h,w=s.shape[:2]; x,y=341-238-w//2,334-h//2; q=p[y:y+h,x:x+w]; p[y:y+h,x:x+w]=np.dstack([q[...,:3]*(1-a)+s[...,:3],np.maximum(q[...,3:],a)])
    p=np.pad(p,((4,4),(4,4),(0,0))); k=cv2.GaussianBlur(cv2.dilate((p[...,3]>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(0,0),.7)[...,None]; ink=np.dstack([np.float32((15,13,23))*k,k]); return (ink*(1-p[...,3:])+p).astype(np.float32)      # the key had eaten its outline into dashes: the line closed behind it
def close(draw,e=(.6,.05,.05),lean_=10):
    """everything drawn at the picture's own size, only the painted wall is enlarged"""
    x0,y0,W=CU; z=1080/W
    if "cu" not in GB_: GB_["cu"]=cv2.GaussianBlur(view(S.glow(PL.copy(),2),*CU).astype(np.float32),(0,0),2.5)
    st=lambda q,p,k,px,py,x,y,rot=0: _stick(q,p,k,px,py,x-x0,y-y0,rot,z=z); pt=lambda q,f: _paint(q,lambda c:(c.translate(-x0,-y0),f(c)),z)
    q=pt(GB_["cu"].copy(),floor_); q=st(q,eyes(*e),RK,625,2110,CX[2]+RX_-lean_,b_(0)-27); return draw(q,st,pt)
def p3(u):
    t=tw(u)
    if t<.47:                                                     # cut while it comes off: the drawing is a seated one, the desk hides that
        dy=0 if t<.27 else (.6,0)[int((t-.27)/.0667)%2] if t<.40 else 1.5
        def d(q,st,pt):
            if t<.13: q=pt(q,desk); return st(q,LIT(),BK,600,812,BGX,BGY)                                  # the bag, and nobody
            q=st(q,k3f(),.212,137,411,BGX,BGY+1-dy); q=pt(q,desk)
            if dy>1: q=pt(q,lambda c:(c.save(),c.translate(BGX,BGY+2.5),c.scale(24,1.7),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.25,.12,.05,.55),c.fill()))
            return q
        return close(d)
    y_=R[0]; im=topr(0,bag_=False,e=(.6,.05,.05)); return view(through(im,0,lambda q:_paint(putk(q,4,CX[2]+76,FL(0)),desk)),*V0)
# ================================================= 4. "Perfetto.": closer; his own pupils go to the robot and back, then the line          19.52-20.467 -> .80
VP=(769,152,170)
@S.once
def fk6(side):
    """drawing 6, its pupils moved inside its own eyes: side -1 to the robot, 0 as drawn"""
    p=fkr(6).copy()
    if not side: return p
    for cx,cy,rx,ry in ((50.3,55.6,6.6,4.3),(77.,55.6,6.6,4.3)):
        cx+=14; cy+=14; Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; eye=np.clip((1.06-np.hypot((X-cx)/rx,(Y-cy)/ry))/.16,0,1); ir=np.clip(4.6-np.hypot(X-cx,Y-cy),0,1); d=3.*side
        o=p[...,:3].copy(); wh=np.float32((250,250,250)); b0=o*(1-(ir*eye)[...,None])+wh*(ir*eye)[...,None]; M=np.float32([[1,0,d],[0,1,.6]]); oi=cv2.warpAffine((o*ir[...,None]).astype(np.float32),M,(p.shape[1],p.shape[0])); ii=cv2.warpAffine(ir.astype(np.float32),M,(p.shape[1],p.shape[0]))*eye; p[...,:3]=b0*(1-ii[...,None])+np.where(ii[...,None]>0,oi/np.maximum(cv2.warpAffine(ir.astype(np.float32),M,(p.shape[1],p.shape[0])),.05)[...,None],0)*ii[...,None]
    return p
def p4(u):
    t=tw(u); x0,y0,W=VP; z=1080/W; UP[0]=True; im=topr(0,bag_=False,e=(.6,.05,.05)); q=view(im,*VP).astype(np.float32); p=fk6(-1 if t<.20 else 0); h,w=fk(6).shape[:2]; k=FKK*.965; fl=R[0]+WH-2; x=XC-42+w/2*k
    q=_stick(q,p,k,w/2+14,h+14,x-x0,fl-y0,0,z=z); return sayp(q,"Perfetto.",330,236,430,160,98,(x+4,R[0]+29),VP,n_(u-.20)) if u>=.20 else q
# ================================================= 5. Cain drags him out: whole pairs, his hand closed round the wrist (nauji/cain_tempia_1..3)          11.80-12.47 -> .733
@S.once
def pair(i): return nkey(NA+"cain_tempia_%d.png"%i)
PAIR=((0,1,729,.199),(6,2,694,.199),(8,2,664,.199),(10,2,638,.199),(12,2,618,.199),(14,3,604,.204))          # from frame, drawing, its left edge, scale (one head size): grab, held | pull, sliding | stop, held
def p5(u):
    k=n_(u)//2*2; _a,i,x,z_=[q for q in PAIR if k>=q[0]][-1]; UP[0]=True
    im=rooms(12.3,R[1],1,("otto","vale"),robo(True,(0,1,1),0,False),skip=((2,1),)); s=win(im,2,1,5); im[s]=PL[s]; nolamp(im); q=pair(i); return view(through(im,1,lambda w:_stick(w,q,z_,0,{1:805,2:808,3:829}[i],x,FL(1)+1)),575,200,380)
# ---------- held faces live: the robot blinks after its verdict; Ruby blinks with her own lids after her smile
_topr=E.topr
def toprb(T,im_t=15.,bag_=True,e=(0,1,1),lean_=0,op=0):
    k=int((NOW[0]-15.87)*FPS+.02)//2 if NOW[0]>=15.87 and T>15. and T<16.3 else -1; return _topr(T,im_t,bag_,{0:HALF,1:SHUT,2:HALF}.get(k,e) if e==(0,1,1) else e,lean_,op)
E.topr=toprb; _head=E.headm
@S.once
def lid(half):
    """her shut eye: the skin of the lid down to her own lower line, the lashes on it; the crease, the wing and everything else stay"""
    p=_head("grin").copy(); sk=np.median(p[440:470,400:440,:3].reshape(-1,3),0)/255.; L_=(((322,380),(345,420),(392,442),(440,402)),[(324,372),(350,371),(390,373),(428,384),(443,400)]); R_2=(((484,402),(530,442),(578,420),(604,380)),[(482,400),(500,382),(540,371),(580,369),(603,371)])
    def f(c):
        for (a,b_1,c_1,d),up_ in (L_,R_2):
            if half: m=lambda q:(q[0],q[1]-(q[1]-382)*.55); b_1,c_1=m(b_1),m(c_1)
            c.new_path(); [c.line_to(*q) for q in up_]; c.line_to(*(d if up_[0][0]<a[0]+5 else a)); (c.curve_to(c_1[0],c_1[1]+4,b_1[0],b_1[1]+4,*a) if up_[0][0]<a[0]+5 else c.curve_to(c_1[0],c_1[1]+4,b_1[0],b_1[1]+4,*a)) if 1 else None; c.close_path(); c.set_source_rgb(sk[2],sk[1],sk[0]); c.fill()
            c.new_path(); c.move_to(*a); c.curve_to(*b_1,*c_1,*d); c.set_source_rgb(.125,.08,.07); c.set_line_width(12); c.stroke()
    q=_paint(p[...,:3].copy(),f,1); p[...,:3]=q; return p
def headb(m):
    k=int((NOW[0]-23.06)*FPS+.02)//2 if NOW[0]>=23.06 else -1; return {0:lid(True),1:lid(False),2:lid(False),3:lid(True)}.get(k,_head(m)) if m=="grin" and 0<=k<4 else _head(m)
E.headm=headb
# ---------- the splice
SPL=[(.60,1.38,17,p1,"robot blinks, looks down at the bag; needs a faster local take (1.25, .65 s)"),(9.02,10.06,24,p2,"shrug, finger on the switch, click on the last sound; needs a faster local take (1.25, .80 s)"),(11.80,12.4667,22,p5,"grab at the lift door, pull through the doorway, stop; then straight into the handshake clip"),(17.72,18.40,22,p3,"close shot: bag, both hands, it comes off the desk; back wide, he already stands beside the desk with it"),(19.52,20.5,26,p4,"closer shot, pupils to the robot, then the line")]
def table():
    L=[]; f=0
    for a,b,n,fn,_w in SPL:
        A_,B0=math.ceil(a*FPS-.02),math.ceil(b*FPS-.02); L+=[(None,k) for k in range(f,A_)]+[(fn,k) for k in range(n)]; f=B0
    return L+[(None,k) for k in range(f,NF)]
TAB=table(); N12=len(TAB)
def new(t):
    """film11's second -> this film's second"""
    d=0.
    for a,b,n,_f,_w in SPL:
        A_,B0=math.ceil(a*FPS-.02)/FPS,math.ceil(b*FPS-.02)/FPS
        if t<A_: break
        if t<B0: return A_+d+(t-A_)*n/FPS/(B0-A_)
        d+=n/FPS-(B0-A_)
    return t+d
def start(i): return [k for k,(q,_k) in enumerate(TAB) if q is (p1,p2,p3,p4,p5)[i-1]][0]/FPS
def frame(f):
    fn,k=TAB[f]
    if fn: return np.clip(fn(k/FPS+1e-4),0,255).astype(np.uint8)
    NOW[0]=k/FPS+1e-4; return E.frame(k)
if __name__=="__main__":
    if B_[0]=="juostos":
        from PIL import Image,ImageDraw,ImageFont
        ft=lambda z_: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z_); v=cv2.VideoCapture(S_+"siusti/Going_Up_juodrastis.mp4"); O=S_+"juosteles/"; J=[]
        NR=(1,2,5,3,4); PICK={5:[0,2,4,10,12,14,16,18,22,26],1:[0,1,3,5,7,9,11,14,17,19],2:[0,4,8,12,14,16,20,22,24,26],3:[0,2,4,6,8,10,12,14,16,20],4:[0,2,4,6,7,8,9,12,18,22]}; PRE={1:3,3:2,5:4}
        for m,(a,b,n,fn,w) in zip(NR,SPL):
            A_=math.ceil(a*FPS-.02)-PRE.get(m,0); st0=[i for i,(q,k) in enumerate(TAB) if q is fn][0]-PRE.get(m,0); I=PICK[m]; W_=Image.new("RGB",(len(I)*306+6,2*(533+34)+40),"white"); d=ImageDraw.Draw(W_); d.text((8,8),"Going Up %d   OLD above, NEW below; %.2f s -> %.2f s"%(m,b-a,n/FPS),font=ft(20),fill=(20,20,20))
            for c,i in enumerate(I):
                v.set(1,A_+i); o=v.read()[1]
                for r,q in enumerate((o,frame(st0+i))): W_.paste(Image.fromarray(cv2.resize(q,(300,533),interpolation=cv2.INTER_AREA)[...,::-1]),(6+c*306,38+r*567)); d.text((10+c*306,38+r*567+536),("%.2f"%((A_+i)/FPS)) if not r else "%.2f"%((A_+i)/FPS),font=ft(18),fill=(150,30,30) if r else (90,90,90))
            W_.save(O+"going_up_%d.png"%m); J.append(dict(n=m,old_start=round(math.ceil(a*FPS-.02)/FPS,3),old_end=round(math.ceil(b*FPS-.02)/FPS,3),new_len=round(n/FPS,3),what=w))
        json.dump(sorted(J,key=lambda q:q['n']),open(O+"going_up.json","w"),indent=1,ensure_ascii=False); print("naujas ilgis",N12/FPS)
    elif B_[0]=="laikai":
        C_=[("virsus",0),("durys",new(2.60)),("vestibiulis",new(3.6667)),("Otto",new(4.1667)),("mygtukas",new(4.9333)),("Otto 2",new(5.7667)),("liftas",new(6.3333)),("rankos",start(3)),("vagyste",start(3)+14/FPS),("Perfetto",start(4)),("veidrodis",new(20.5)),("",N12/FPS)]
        json.dump([[n,round(a,4),round(b,4)] for (n,a),(_n,b) in zip(C_,C_[1:])],open(S_+"patikra_2/v12/cuts.json","w"),ensure_ascii=False); json.dump(dict(N=N12,start={i:start(i) for i in range(1,6)},segs=[[math.ceil(a*FPS-.02)/FPS,math.ceil(b*FPS-.02)/FPS,n/FPS] for a,b,n,_f,_w in SPL]),open(S_+"patikra_2/v12/laikai.json","w")); print(C_)
    elif B_[0].endswith(".mkv"):
        a,b=(int(x) for x in B_[1].split("-")); oh=OWD*16//9; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","libx264","-qp","0","-preset","ultrafast",B_[0]],stdin=subprocess.PIPE)
        for f in range(a,min(b,N12)): p.stdin.write(cv2.resize(frame(f),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
