"""Not Mine (money heist 5), kadrai v3, after the audit of 2 Jan 2027.   . /tmp/cv/env.sh; for a in '1 2' '3 4' '5 6' '7 8' '9A 9B' '10a 10b' '11a 11b' '12a 12b' lapas; do python3 nm_v3.py $a; done
   -> st/NAME.png, then Not_Mine_kadrai_v3.png.   House, figures and edges come from ../v2 (nm_base, nm_v2), lamp, bag, sticker and shadow from ../../bendri/v2"""
import sys; ME6="/home/claude/ag/heist/serijos/s5/v3/"; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v2")
import nm_v2 as N; from nm_v2 import *; import nm_base as NB
sys.path.insert(0,"/home/claude/ag/heist/serijos/bendri/v2"); import daiktai_v2 as D2
_st,_pt=NB._st,NB._pt; A5=NB.NMA; MOON=(1.02,.99,.97)
# ---------- shared things, v2
def lampz(k,state,hole=128): return D2.lamp(k,state,hole,ln=2.5,warm=(.40,.335,.31),post=(.135,.155,.225),postl=(.24,.28,.385),glow=(.94,.72,.34),core=(.98,.88,.62))
def lampin(s,x,y,k,state,hole=128):
    z=k*s.k; P=lampz(z,state if isinstance(state,str) else ("ON" if state else "OFF"),hole)[:,::-1].copy(); return s.st(P,1/s.k,P.shape[1]-DK.LFX*z,DK.LFY*z,x,y)
N.lampin=lampin
def bagk(s,state,x,y,fig,peel=None,k=.080,sh=1.):
    """the bag on his knees: its foot on x,y; fig(s) draws the sitter: his shape takes the contact shadow"""
    z=min(k*s.k,3.); e=s.q; a=type("F",(),{})()                 # the sitter's shape on this picture
    t=s.tint; s.tint=None; s.q=np.zeros_like(e); fig(s); A=s.q.copy(); s.q=np.full_like(e,255.); fig(s); al=1-np.clip((s.q-A).mean(2)/255,0,1); s.q=e; s.tint=t
    S=D2.shadow(z,"knees"); lay=np.zeros((1920,1080,4),np.float32); M_=np.float32([[k*s.k/z,0,s.X(x,y)[0]-600*k*s.k],[0,k*s.k/z,s.X(x,y)[1]-812*k*s.k]]); lay=cv2.warpAffine(S,M_,(1080,1920)); s.q=s.q*(1-lay[...,3:]*al[...,None]*sh)+lay[...,:3]*(255 if lay[...,:3].max()<=1.01 and lay[...,3].max()>.05 else 1)*al[...,None]*sh
    P=D2.bag(z,state,peel); return s.st(P,k/z,600*z,812*z,x,y)
@b.once
def inked(n,k=5,sg=1.0,ink=1.1):
    """a whole cell of film 4's sheets enlarged k times for the near pictures: the key had eaten its outer ink line and left the edge in steps, so the same edge is smoothed and the line drawn again inside it; nothing else of the drawing changes"""
    p=N.hug2(n) if n in (118,507) else gg(n); a=p[...,3]; c=p[...,:3]/np.maximum(a[...,None],.02); s=cv2.erode((a>.97).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); w=s.copy(); col=c*w[...,None]
    for _ in range(16): W=cv2.blur(w,(3,3)); C_=cv2.blur(col,(3,3)); m=(w==0)&(W>1e-4); col[m]=C_[m]/W[m][:,None]; w[m]=1
    P=NB.up2(np.dstack([col,np.ones_like(a)]),k)[...,:3]; h,w_=P.shape[:2]; d=(cv2.GaussianBlur(cv2.resize(a,(w_,h),interpolation=cv2.INTER_CUBIC),(0,0),sg*k)-.5)*sg*k*2.5066
    al=np.clip(d+.5,0,1); i=np.clip(ink*k-d+.5,0,1)[...,None]; P=P*(1-i)+np.float32((26,18,24))*i; return np.dstack([P*al[...,None],al]).astype(np.float32)
def cellz(s,n,k,px,py,x,y,rot=0):
    """put the cell (its point px,py on x,y) at scale k, enlarged as much as this picture needs"""
    z=int(np.clip(np.ceil(k*s.k),2,5)); return s.st(inked(n,z,.8 if n==407 else 1.,.7 if n==407 else 1.1),k/z,px*z,py*z,x,y,rot)
def nseat(s,n,k=.50): h,w=g(n).shape[:2]; return cellz(s,n,k,w*.45,h*.64,HX+4,HY+8)
N.fseat=nseat
# ---------- 1, 2: the question
def n1():
    s=N.street(plate("A",lambda:hus(HALL,dim=STREET)),True,lambda s:nseat(s,118),("valo_pistoleta",1,MUX,1590,232))
    return say(s,"Who stole the bag?",196,640,676,156,76,s.X(287,1412),690).out()
def n2():
    f0=lambda s:fwave(s)
    def f(s): f0(s); bagk(s,"dry",HX+2,HY+12,f0)
    s=N.street(plate("A",lambda:hus(HALL,dim=STREET)),True,f,("valo_pistoleta",7,MUX,1590,232))
    return say(s,"Me.",44,640,250,160,96,s.X(97,1322),158).out()
# ---------- 5: the shot; the glass stays whole
def n5():
    lit=HALL-{(1,2),(1,1),(0,3),(1,3),(2,3),(0,2),(2,2),(2,4),"lift"}
    im=plate("D",lambda:hus(lit,dim=STREET,ppl=("otto:225","pat","boy","valesw","caino","suzan","don","robot","pam:8")))
    s=Shot(im,MX0,MY0,MW); carin(s); s.q=dusk(s.q,NIGHT); s.tint=FIG; nseat(s,507); s.tint=(.97,.95,.94); man(s,"issauna",24,MUX,1590,232,20000); s.tint=None
    x,y,k=LAMP; lampin(s,x,y,k,"OFF",(y-HOLE)/k)
    def f(c):
        for w,col in ((9.,INK),(4.6,(1,.97,.85))): c.move_to(MUX+93,HOLE); c.line_to(x-28,HOLE); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        spark(c,x-25,HOLE,13,33,9,.2)
        for i,yy in enumerate((1396,1316,1236,1156)): c.move_to(x-22,yy+16); c.line_to(x-31-3*(i%2),yy+5); c.line_to(x-23,yy-2); c.line_to(x-32,yy-15); c.set_source_rgb(1,.90,.45); c.set_line_width(4); c.stroke()
    def kick(c):
        for r in (76,86): c.new_path(); c.arc(MUX+5,1462,r,-.62,-.17); c.set_source_rgb(1,1,1); c.set_line_width(3.); c.stroke()
        for q in ((MUX+90,1463,7.),(MUX+101,1459,5.4),(MUX+77,1385,2.6),(MUX+82,1374,3.6)): puff(c,*q)
    s.pt(f); s.pt(lambda c:cloth(c,328,1552,.5,1.15)); s.pt(kick); return s.out()
def rag(s): return s.pt(lambda c:(c.save(),c.translate(338,1612),c.scale(1,.5),cloth(c,0,0,.35,1.05),c.restore()))
# ---------- Cain's room: his own stickers, the same as the one on the bag
def yes_things(s):
    """a YES. poster on his wall, a pile of the same stickers on his little table"""
    x,y=CX[0]+13,RY[1]+17
    def f(c): c.rectangle(x,y,43,57); fill(c,(.97,.96,.92),2.4); c.rectangle(x+2.5,y+46,19,8); c.set_source_rgb(.13,.27,.66); c.fill(); c.rectangle(x+21.5,y+46,19,8); c.set_source_rgb(.84,.15,.17); c.fill()
    s.pt(f); z=(36/250.)*s.k; P=D2.sticker(z); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,x+21.5,y+24); X,Y=CX[0]+150,RY[1]+130.5
    for i in range(5): s.pt(lambda c:(c.save(),c.translate(X+(i%2)*.9,Y-2-i*2.6),c.scale(10.5,3.2),c.arc(0,0,1,0,7),c.restore(),fill(c,(.97,.96,.92) if i%2 else (.84,.15,.17),1.5)))
    P=D2.sticker(21/250.*s.k); return s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,X-1,Y-24,-8)
PL0=b.PL
def house(yes):
    """the house's empty plate with or without his stickers in the room"""
    if not yes: b.PL=PL0; return
    w=type("S",(Shot,),{"__init__":lambda s:None})(); w.x0=w.y0=0; w.k=Z; w.tint=None; w.q=PL0.astype(np.float32).copy(); yes_things(w); m=win(PL0,0,1); q=PL0.copy(); q[m]=w.q[m]; b.PL=q
def n6():
    house(True); q=N.n6(); house(False); return q
def n7():
    lit={(0,0),(0,1),(2,1)}; im=plate("F",lambda:hus(lit,ppl=("otto:225","pat","boy","valesw","caino","suzan","don","robot","pam:16"))); f=lambda s:nseat(s,506)
    s=Shot(im,-98,1106,336); carin(s); s.q=dusk(s.q,NIGHT); rag(s); s.tint=FIG; f(s); bagk(s,"wet",HX+2,HY+13,f); s.pt(lambda c:wet(c,HX+2,HY+2)); must205(s,84,1371,.54); s.tint=None
    s.pt(lambda c:[drop(c,x,y,r) for x,y,r in ((109,1146,5.0),(113,1179,3.8),(108,1211,4.4))])
    return say(s,"Whose is this?",44,250,520,166,76,s.X(7,1386),170).out()
def n9(badge=False):
    """A: his own stickers beside him; B: the same badge on his lapel, as in his rally picture (Ruby TV, you.jpg)"""
    im=plate("G9",lambda:hus({(0,1)},act={(0,1)},ppl=("otto:225","pat","boy","valesw","suz4","don","robot","pam:16")))
    bald,wig=b.rgba(CG+"hug_bald.png").copy(),b.rgba(CG+"wig_front.png"); bald[1900 if badge else 1500:]=0
    def f(s):
        x=CX[0]+86
        if badge: k=.064; y=RY[1]+76.7; wy=RY[1]+25.5; L=((-36,42,-9,4),(-34,30,-9,-2),(42,42,9,4),(43,29,9,-2))
        else: yes_things(s); k=.074; y=RY[1]+92; wy=RY[1]+28; L=((44,44,9,4),(46,31,9,-2),(40,20,7,-6))
        s.st(bald,k,655,1160,x,y)
        if badge: P=D2.sticker(13/250.*s.k); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,x+20.5,y+1.6,-6)
        frontz(s,0,1,CHAIR); s.st(wig,k,790,560,x+4,wy,14 if badge else 10)
        s.pt(lambda c:([(c.move_to(x+a,RY[1]+b0),c.line_to(x+a+d,RY[1]+b0+e)) for a,b0,d,e in L],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=box1(im,0,1); inroom(s,0,1,f); return say(s,"Not mine!",250,BY_,580,190,112,s.X(CX[0]+86,RY[1]+(83 if badge else 84)),520,"t").out()
# ---------- 10: two pictures, one joke each, the moon on both
def beam(s,P,k=1.55):
    """the moon: one flat lighter shape with a hard edge"""
    Q=[s.X(*p) for p in P]; m=M._paint(np.zeros((1920,1080,3),np.float32),lambda c:([c.line_to(*p) for p in Q],c.close_path(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255; s.q=s.q*(1+(k-1)*m)+np.float32((16,10,6))*m; return s
import inspect
_src=inspect.getsource(N.must205).replace('p=gg(205); ','').replace('s.st(p,k,LENS[0],LENS[1],lx,ly)','cellz(s,205,k,LENS[0],LENS[1],lx,ly)'); exec(_src)
def over_sill(s,rot,x,y,fig=MOON,dark=(.30,.24,.22)):
    """Cain (fk_407, whole) lies with his belly on his ledge: his hip on x,y; the legs stay in the room, dark behind the glass"""
    z0=s.q.copy(); s.tint=fig; cellz(s,407,.50,205,215,x,y,rot); A=s.q; s.q=z0.copy(); s.tint=dark; cellz(s,407,.50,205,215,x,y,rot); s.tint=None
    f=CX[0]+4.4; xw=int(s.X(f,0)[0]); yb=int(s.X(0,b_(1)-3)[1]); xl=int(s.X(200,0)[0]); A[:,xw:]=s.q[:,xw:]; A[yb:,xl:]=z0[yb:,xl:]; s.q=A
    return s.pt(lambda c:(c.move_to(f,RY[1]+4),c.line_to(f,b_(1)-4),c.set_source_rgb(.050,.040,.075),c.set_line_width(4.2),c.stroke()))
def n10a(rot=58,x=218,y=578,W=290):
    """he opens his window again and hangs over the ledge after his bag; the thief, near us, holds his hands up to him"""
    s=Shot(plate("H",NIGHT_),-6,470,W); s.q=dusk(s.q,NIGHT); beam(s,((-60,380),(110,380),(330,800),(330,1050),(140,1050)))
    over_sill(s,rot,x,y); keep=s.x0,s.y0,s.k; s.k=1080/195.; s.x0,s.y0=HX-440/s.k,HY-1385/s.k; f=lambda s:nseat(s,506); s.pt(lambda c:(c.rectangle(-900,1462,2000,420),c.set_source_rgb(.118,.125,.215),c.fill())); q=s.q.copy()
    carin(s); m=np.abs(s.q-q).max(2,keepdims=True)>.5; s.q=np.where(m,s.q*np.float32((.74,.68,.66)),s.q); s.tint=MOON; f(s); bagk(s,"wet",HX+2,HY+13,f); s.tint=None; s.x0,s.y0,s.k=keep; return s.out()
def n10b():
    """he has found the hole he made himself; the thief sits right behind him with both hands up"""
    s=Shot(plate("H",NIGHT_),48,962,408); carin(s); s.q=dusk(s.q,NIGHT); beam(s,((40,960),(190,960),(430,1500),(430,1690),(95,1690)),1.5); rag(s); s.tint=MOON; f=lambda s:nseat(s,506); f(s); bagk(s,"wet",HX+2,HY+13,f)
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; must205(s,x-1,HOLE,.60,True); s.tint=None; return s.out()
# ---------- 11: what the camera saw
def lionpic(state="gone",peel=None,ui=True,fall=True,W=132.):
    im=plate("H",NIGHT_); x0,y0=HX+4-W/2,1262.
    s=Shot(im,x0,y0,W,sharp=False); s.q=cv2.GaussianBlur(s.q,(0,0),9); cx0,cx1,cy0,cy1=230,660,300,1000
    for n in ("back","dent"): s.st(sub(carp(n),cx0,cy0,cx1,cy1),.40,958-cx0,1010-cy0,X0,Y0)
    s.q=dusk(s.q,(.72,.66,.64)); s.tint=(.97,.95,.94); f=lambda s:nseat(s,113); f(s); bagk(s,state,HX+6,HY+15,f,peel)
    if fall: S_=D2.sticker(.080*s.k,wet=True); s.st(S_,1/s.k,S_.shape[1]/2,S_.shape[0]/2,HX+33,HY+32,-38); s.pt(lambda c:([(c.move_to(HX+a_,HY+18),c.line_to(HX+a_,HY+d_)) for a_,d_ in ((26,24),(33,21),(40,24))],c.set_source_rgba(1,1,1,.9),c.set_line_width(1.),c.stroke()))
    s.tint=None
    if ui: live(s)
    return s
# ---------- 12: the same lion on his wall
def tvpic(w,h):
    q=lionpic(ui=False,fall=False).q; hh=int(1080*h/w); y1=1300; c=q[y1-hh:y1].copy(); z=1080/w; return _pt(c,lambda c_:(c_.rectangle(20*z,18*z,104*z,40*z),fill(c_,(.88,.12,.14)),c_.arc(39*z,38*z,6.5*z,0,7),fill(c_,(1,1,1)),c_.select_font_face("Lilita One"),c_.set_font_size(27*z),c_.move_to(53*z,47.5*z),c_.set_source_rgb(1,1,1),c_.show_text("LIVE")),1)
def plaque(im,x,y,r):
    """the lion of film 1's door (a dark disc, the gold lion on it), now on his wall: the very drawing that is on the bag"""
    def f(c):
        c.arc(x+5,y+9,r+6,0,7); c.set_source_rgba(.08,.02,.04,.45); c.fill(); c.arc(x,y,r,0,7); fill(c,(.66,.47,.20),8); c.arc(x,y,r*.90,0,7); fill(c,(.13,.05,.06),4); c.save(); c.translate(x,y); c.scale(r/30.,r/30.); D2.G["lion_mark"](c); c.restore()
    return _pt(im,f,1)
def club(deg,card,line):
    sys.path.insert(0,"/home/claude/ag/heist/club"); import club_kit as K_; from sheets import cell
    TX,TY,TW,TH=30,840,540,566; pic=tvpic(TW-52,TH-78); D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,312,1.42,deg); im=plaque(im,300,632,118)
    p=cell("dad16",card); x0,y0,x1,y1=b.box(p); im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496,z=1)
    im=K_.table(im,"front",.86); g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); [K_.card(c_,586+i*9,1492+i*2,-.16+.09*i,1.15) for i in range(3) if card!=1]; im=K_.over(im,g_); im=N.tvset(im,pic,TX,TY,TW,TH); s=type("F",(),{})(); s.q=im
    if line: say(s,line,486,560,450,150,80,(611,988),535)
    return s.q.clip(0,255).astype(np.uint8)
SH={"1":n1,"2":n2,"3":N.n3,"4":N.n4,"5":n5,"6":n6,"7":n7,"8":N.n8,"9A":n9,"9B":lambda:n9(True),"10a":n10a,"10b":n10b,"11a":lambda:lionpic("half",ui=True,fall=False).out(),"11b":lambda:lionpic().out(),"12a":lambda:club(180,1,None),"12b":lambda:club(0,4,"We're open.")}
CAP={"1":("0,0","„Who stole the bag?“","Klausia namo ir ramiai valo pistoletą. Vagis už nugaros."),"2":("1,4","„Me.“","Vagis prisipažįsta. Niekas neatsisuka."),"3":("2,7","„No comment.“","Vale užsigesina pats. Tik 1 sekundė."),"4":("3,7","„I'm asleep.“","Lempa užgesinta, žaidimas ne."),"5":("5,0","ŠŪVIS","Netyčia, į stulpą. Stiklas sveikas, šviesa mirkteli ir užgęsta."),
"6":("6,5","PAM KAVA","Kava išlekia pro langą. Cain kambaryje tie patys YES. lipdukai."),"7":("7,9","„Whose is this?“","Mato lipduką, nemato žmogaus. Vagis kelia abi rankas."),"8":("9,8","„Ask him.“","Suzan išduoda vyrą. Trūksta pozos su rodančia ranka."),"9A":("11,0","„Not mine!“","Jo plakatas ir lipdukų krūva. Perukas pašoka."),"9B":("","9 kadro kitas variantas","Vietoj plakato ženkliukas ant švarko."),
"10a":("12,9","CAIN SIEKIA","Kabo per savo palangę. Vagis kelia rankas į jį."),"10b":("14,2","SKYLĖ","Tyrėjas tiria savo paties skylę. Vagis jam už nugaros."),"11a":("15,5","LIVE","Šlapias lipdukas atsilupa."),"11b":("16,3","LIŪTAS","Lipdukas nukrinta. 0,9 s tyla, šypsena nesikeičia."),"12a":("17,8","CLOSED","Tas pats liūtas televizoriuje ir ant sienos. Pauzė."),"12b":("18,9","„We're open.“","Padėjo kortas. Lentelė apsivertė. Jis nesišypso.")}
def sheet(w=450,g_=16,top=96,cap=112,name="Not_Mine_kadrai_v3.png",words=True):
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b_=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b_ else ""),s); h=w*16//9; n=len(CAP); S=Image.new("RGB",(g_+6*(w+g_),top+(n+5)//6*(h+cap+g_)),"white"); d=ImageDraw.Draw(S); K_=(28,24,26)
    d.text((g_,24),"5 serija „Not Mine“, kadrai v3",font=F(40),fill=K_); d.text((S.width-g_,36),"filmas 21,5 s",font=F(26,False),fill=(90,86,88),anchor="ra")
    for i,(k_,(s,l,t_)) in enumerate(CAP.items()):
        x=g_+i%6*(w+g_); y=top+i//6*(h+cap+g_); d.text((x,y),k_,font=F(30),fill=(196,30,38)); d.text((x+74,y+6),s+(" s" if s else ""),font=F(23,False),fill=(90,86,88)); d.text((x+w,y+6),l,font=F(23),fill=K_,anchor="ra"); L=[""]
        for q in t_.split():
            if d.textlength(L[-1]+" "+q,font=F(20,False))>w: L.append("")
            L[-1]=(L[-1]+" "+q).strip()
        assert len(L)<3,t_
        for j,q in enumerate(L): d.text((x,y+44+j*26),q,font=F(20,False),fill=K_)
        S.paste(Image.open(ME6+"st/%s.png"%k_).convert("RGB").resize((w,h),Image.LANCZOS),(x,y+cap-8))
    S.save(ME6+name); print(S.size)
if __name__=="__main__":
    import resource,time
    for i,f in SH.items():
        if i in A5: t0=time.time(); cv2.imwrite(ME6+"st/%s.png"%i,f()); print(i,"%.1f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)
    if "lapas" in A5: sheet()
