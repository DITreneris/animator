"""Going Up, the revised scenes as stills (2 Jan 2027, after the gates and two cold viewers). No film. Whole library drawings only.
   . /tmp/cv/env.sh; python3 perziura_v10.py [name ...] | lapas        -> NAME.png, Going_Up_perziura_v10.png"""
import sys,os; ARG_=sys.argv[1:]; sys.argv=["x"]; sys.dont_write_bytecode=True; HERE="/home/claude/ag/heist/serijos/patikra_2/v10/"; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_2/v9","/home/claude/ag/heist/serijos/s5/v2"]
import cv2,math,numpy as np,cairo
if 1:
    import pataisymai_2d as P; g={"__name__":"film9","__file__":P.F}; exec(compile(P.T,P.F,"exec"),g); globals().update({k:v for k,v in g.items() if k[:2]!="__"})
    HERE="/home/claude/ag/heist/serijos/patikra_2/v10/"; NA="/home/claude/ag/heist/serijos/nauji/"; E4="/home/claude/ag/heist/ep4/src/"; RL_="/home/claude/ag/heist/namas/B/src/the-blueprint__rough_work__pic_hands__robot_gemini__library_v1__robot_library_D_basic.png"
    FL=lambda j:b_(j)-4
# ---------- one doorway for every floor: between the room and the lift, in the building's steel; a sliding leaf shuts it when the lift is not there
OX0,OX1,OT=762,810,17
def doorway(c,j,open_):
    y,f=RY[j],b_(j)-3
    c.rectangle(OX0,y+OT,OX1-OX0,f-y-OT)
    if open_: c.new_path()
    else:
        fill(c,(.20,.25,.36),0); c.rectangle(OX0+7,y+OT+8,OX1-OX0-14,f-y-OT-14); c.set_source_rgb(.15,.19,.29); c.fill(); c.rectangle(OX1-13,y+92,4,26); c.set_source_rgb(.48,.56,.70); c.fill()
    for x in (() if open_ else (OX0+1,OX1-1)): c.move_to(x,y+OT); c.line_to(x,f); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.rectangle(OX0,y+1,OX1-OX0,OT-1); fill(c,(.38,.46,.60),0)
    for yy in (y+1,y+OT): c.move_to(OX0,yy); c.line_to(OX1,yy); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.arc((OX0+OX1)/2,y+9,4.6,0,7); fill(c,(1,.83,.25) if open_ else (.20,.24,.36),2.6)
    c.move_to(OX0,f+1); c.line_to(OX1,f+1); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def through(im,j,f,lift=True):
    """f draws; seen only in the room, in the doorway and in the lift of floor j: a person may stand anywhere between them"""
    o=im.copy(); im=f(im); m=np.zeros(im.shape[:2],bool); m[win(im,2,j)]=1; m[int((RY[j]+OT+2)*Z):int((b_(j)-2)*Z),OX0*Z-12:OX1*Z+2]=1
    if lift: m[int((RY[j]+18)*Z):int((RY[j]+WH+4)*Z),IN_[0]*Z-6:IN_[2]*Z]=1
    o[m]=im[m]; return o
def house(t,y,open_=None,skip=(),extra=()):
    """the film's own rooms at story time t (v9), the lift at y, every doorway; skip: windows that are drawn anew"""
    im=windows(BASE.copy(),t)
    for i,j in skip: im[win(im,i,j,1)]=BASE[win(im,i,j,1)]
    for i,j,k,f,a in extra: im[win(im,i,j,1)]=patch(i,j,k,f,a)
    im=cabin2(im,y); im=passage(im,open_); im=_paint(im,lambda c:[doorway(c,j,j==open_) for j in (0,1,2,3)]); im=_paint(im,lambda c:arrow(c,y)); return car(im)
UP=[True]
def passage(im,j):
    """open: the lift and the room are one space, the lift's own wood wall and floor go on to the room (its own pixels, the strip beside the opening)"""
    if j is None: return im
    a,b=int((RY[j]+OT)*Z),int((b_(j)-3)*Z); q=im[a:b,813*Z:818*Z].mean(1,keepdims=True); q=cv2.GaussianBlur(q,(1,5),0).reshape(b-a,1,3); u=np.linspace(.80,1.,(OX1+2-OX0)*Z)[None,:,None]; q=np.repeat(q,(OX1+2-OX0)*Z,1); im[a:b,OX0*Z:(OX1+2)*Z]=q*np.where(u<.90,.86,1.); return im
def arrow(c,y): x=LX+LW/2; s=1 if UP[0] else -1; c.move_to(x,76-s*14); c.line_to(x+20,76+s*12); c.line_to(x-20,76+s*12); c.close_path(); fill(c,(1,.83,.25),5); c.arc(LM,RY[4]+WH/2,9,0,7); fill(c,(.20,.24,.36),4)
def view(im,x0,y0,W): s=1080/W/Z; return cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
V0=(575,-20,380)                                              # frame 0, and the picture the camera reaches inside the mirror
def say(q,t,x,y,w,h,size,tip,V): k=1080/V[2]; return bub(q,t,x,y,w,h,size,((tip[0]-V[0])*k,(tip[1]-V[1])*k))
def put(n,q): cv2.imwrite(HERE+n+".png",np.clip(q,0,255).astype(np.uint8))
def nkey(f): p=cv2.imread(f,-1).astype(np.float32); p[...,3]/=255; p[...,:3]*=p[...,3:]; return p
@S.once
def rimmed(f):
    """any drawing with the green bag: the series' light rim round the bag"""
    p=np.pad(nkey(f),((14,14),(14,14),(0,0))); a=p[...,3]; c=p[...,:3]/np.maximum(a[...,None],.05); q=((c[...,1]>c[...,2]+12)&(c[...,1]>c[...,0]+4)&(a>.6)).astype(np.uint8); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k,l,s,_=cv2.connectedComponentsWithStats(q); q=(l==1+int(s[1:,4].argmax())).astype(np.float32); d=cv2.GaussianBlur(cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(0,0),.8)*(1-a); return (p+np.dstack([d*196,d*214,d*190,d])).astype(np.float32)
@S.once
def rcell(n,K=3):
    """the robot of the library sheet D, cell n: the grey ground outside its outline gone, enlarged"""
    a=cv2.imread(RL_); w=313.5; i,j=(n-1)//4,(n-1)%4; c=a[int(i*w)+4:int((i+1)*w)-3,int(j*w)+4:int((j+1)*w)-3]; c=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32); bg=np.median(c[:60].reshape(-1,3),0); d=np.abs(c-bg).max(2); _n,l,st_,_c=cv2.connectedComponentsWithStats((d<20).astype(np.uint8),connectivity=4); e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0}; m=(~np.isin(l,list(e))).astype(np.uint8); al=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.2); return np.dstack([c*al[...,None],al]).astype(np.float32)
def rob(im,n,bagat=None):
    """the robot in pose n behind its desk, its head as big and where it always is"""
    def f(q):
        q=_paint(S.glow(q,2),floor_); p=rcell(n); q=_stick(q,p,69/(97*3.),153*3,119*3,CX[2]+RX_,b_(0)-27-82); q=_paint(q,desk); return q
    return inwin(im,2,0,f)
def lift_lines(im,y,up): return _paint(im,lambda c:([(c.move_to(x,y+d),c.line_to(x,y+d+l)) for x,d,l in ((LX+32,WH+26,70),(LX+75,WH+34,100),(LX+118,WH+28,60))] if up else [(c.move_to(x,y-22-d),c.line_to(x,y-22-d-l)) for x,d,l in ((LX+32,0,70),(LX+75,10,100),(LX+118,4,60))],c.set_source_rgba(1,1,1,.9),c.set_line_width(5),c.stroke()))
SC={}
hs0=hs
@S.once
def hs(n,cut=None):
    """without the crumbs that the old key left beside the men"""
    p=hs0(n,cut); _n,l,st_,_c=cv2.connectedComponentsWithStats((p[...,3]>.3).astype(np.uint8)); k=np.isin(l,[i for i in range(1,_n) if st_[i,4]>3000]); return p*cv2.dilate(k.astype(np.float32),np.ones((5,5),np.uint8))[...,None]
g["hs"]=hs
def scene(f): SC[f.__name__]=f; return f
# ================================================= 1. the opening: only the top floor
def top0(bagx=None,rb=None,cain=None,t=.0,y=None):
    UP[0]=False; im=house(.1,RY[0] if y is None else y,0 if y is None else None,skip=((2,0),)); im=rob(im,rb) if rb else im; return im
@scene
def a1():
    im=top0(rb=5); im=through(im,0,lambda q:_stick(man(q,cainp(5),150,XC+6,FL(0)),LIT(),.082,600,600,776,RY[0]+88,-24))
    im=_paint(im,lambda c:([(c.move_to(x,y),c.line_to(x+17,y+1)) for x,y in ((812,RY[0]+70),(816,RY[0]+84))],c.set_source_rgb(1,1,1),c.set_line_width(3.2),c.stroke())); put("a1",view(im,*V0))
@scene
def a2():
    im=top0(rb=5); im=through(im,0,lambda q:_stick(man(q,cainp(5),150,XC+6,FL(0)),LIT(),.060,600,812,CX[2]+RX_+2,BGY-3,-7))
    im=_paint(im,lambda c:([(c.move_to(x,y),c.line_to(x+d,y+e)) for x,y,d,e in ((700,RY[0]+96,26,-5),(704,RY[0]+108,22,-2))],c.set_source_rgb(1,1,1),c.set_line_width(3.2),c.stroke())); put("a2",view(im,*V0))
@scene
def a3():
    UP[0]=False; im=house(.7,RY[0],0); im=through(im,0,lambda q:man(q,cainp(10),158,XC,FL(0))); put("a3",say(view(im,*V0),"Guard this.",300,1190,600,165,100,(XC-14,b_(0)-8),V0))
# ================================================= 2. the dentist wants him
V4=(408,600,530)
def den(o,x,flip,y,r,t=3.9,lit=True,n=1,hh=.455):
    UP[0]=True; im=house(t,y,skip=((1,4),)); k=S4(o); k=k[:,::-1] if flip else k
    def f(q):
        q=patch(1,4,("otto_graztas.png",0,0),lambda a,b:a,True) if 0 else q; s=win(q,1,4,1); q[s]=PL[s]; h,w=k.shape[:2]; return _stick(q,k,hh,w/2,h,CX[1]+x,b_(4)-5)
    im=inwin(im,1,4,f); im=im if lit else im; return inside(im,y,lambda q:r(q,y+WH-2)) if r else im
BTN=(902,90)
def button(im,y,on,hit=False):
    def f(c):
        c.rectangle(895,y+74,13,34); fill(c,(.62,.66,.74),2.4); c.arc(901.5,y+84,4.2,0,7); fill(c,(1,.25,.2) if on else (.35,.2,.2),1.8); c.arc(901.5,y+98,4.2,0,7); fill(c,(.35,.38,.45),1.8)
        if hit: [(c.move_to(896+a*9,y+84+b_y*9),c.line_to(896+a*20,y+84+b_y*20)) for a,b_y in ((-.75,-.75),(-.2,-1),(-.95,-.25))]; c.set_source_rgb(1,1,1); c.set_line_width(3); c.stroke()
    return _paint(im,f)
@scene
def b1():
    im=den(222,62,True,RY[4],lambda q,fl:man(q,F("tarp",1),150,XC,fl,True)); im=button(im,RY[4],False); put("b1",view(im,*V4))
@scene
def b2():
    im=den(224,76,True,RY[4],lambda q,fl:man(q,F("reakcijos",5),158,XC+4,fl)); im=button(im,RY[4],False); im=_paint(im,lambda c:([(c.arc(CX[1]+144,RY[4]+62,r,-.7,.5),c.new_sub_path()) for r in (11,18)],c.set_source_rgb(1,1,1),c.set_line_width(3.4),c.stroke())); put("b2",view(im,*V4))
@scene
def b3():
    im=den(226,84,True,RY[4],lambda q,fl:man(button(q,RY[4],True),F("tarp",8),146,XC-4,fl)); im=button_hit(im,RY[4]); put("b3",view(im,*V4))
def button_hit(im,y): return _paint(im,lambda c:([(c.move_to(900+a*9,y+84+e*9),c.line_to(900+a*19,y+84+e*19)) for a,e in ((-.75,-1.1),(-.1,-1.3),(.5,-1.1))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
@scene
def b4():
    y=RY[4]-165; im=den(227,80,True,y,lambda q,fl:man(q,F("reakcijos",13),150,XC,fl)); im=lift_lines(im,y,True); put("b4",view(im,*V4))
# ================================================= 3. Mr. Vale sees everything, and switches his light off
V2=(405,330,560)
@S.once
def vcell(sh,n):
    from nm_base import key_cream
    a=cv2.imread(E4+"vale%s.jpg"%sh).astype(np.float32); i,j=(n-1)//4,(n-1)%4; c=a[i*512+6:(i+1)*512-6,j*512+6:(j+1)*512-6]; return key_cream(c,low=10.,hole=700,bg=np.median(c[20:200,10:60].reshape(-1,3),0))
def val(sh,n,lit=True,x=0):
    def f(q):
        s=win(q,1,2,1); q[s]=PL[s]; q=_stick(q,vcell(sh,n),.345,250,0,CX[1]+84+x,RY[2]+14); return GU.front(q,1,2,rm(1,2,VDESK))
    return f
def vsc(sh,n,r,y=RY[2],lit=True,x=0):
    UP[0]=True; im=house(8.0,y,2 if y==RY[2] else None,skip=((1,2),)); im=inwin(im,1,2,val(sh,n,x=x))
    if not lit: s=win(im,1,2,1); a=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(a*.6+im[s]*.4)*.10
    return inside(im,y,lambda q:r(q,y+WH-2))
statue=lambda q,fl:man(q,F("reakcijos",15),156,XC,fl,True)
@scene
def c1(): put("c1",view(vsc("D",14,statue),*V2))
@scene
def c2(): put("c2",view(vsc("E",2,statue),*V2))
@scene
def c3(): put("c3",say(view(vsc("E",11,statue),*V2),"Not impressed.",70,1100,620,180,88,(CX[1]+70,b_(2)-10),V2))
@scene
def c4():
    im=vsc("D",13,statue,x=-8); im=_paint(im,lambda c:([(c.move_to(CX[1]+147+a*12,RY[2]+104+e*17),c.line_to(CX[1]+147+a*26,RY[2]+104+e*26)) for a,e in ((0,-1),(.7,-.7),(-.7,-.7))],c.set_source_rgb(1,1,1),c.set_line_width(3.2),c.stroke())); put("c4",view(im,*V2))
@scene
def c5(): put("c5",view(vsc("D",13,lambda q,fl:man(q,F("reakcijos",14),152,XC,fl,True),lit=False,x=-8),*V2))
# ================================================= 4. through the doorway
V1=(575,200,380)
def hk(f): UP[0]=True; im=house(12.3,RY[1],1,skip=((2,1),)); s=win(im,2,1,5); im[s]=PL[s]; y_=int((RY[1]+70)*Z); im[y_:y_+46*Z,750*Z:761*Z]=im[y_:y_+46*Z,739*Z:750*Z][:,::-1]; return through(im,1,f)
@scene
def d1(): put("d1",view(hk(lambda q:man(man(q,F("tarp",5),152,XC+10,FL(1),True),cainp(7),158,CX[2]+150,FL(1))),*V1))
@scene
def d2(): put("d2",view(hk(lambda q:man(man(q,F("reakcijos",8),118,790,FL(1),True),cainp(6),158,CX[2]+74,FL(1))),*V1))
@scene
def d3(): put("d3",view(hk(lambda q:man(clip(q,28,CX[2]+78,FL(1),half=True),F("tarp",7),152,CX[2]+146,FL(1),True)),*V1))
@scene
def d4(): put("d4",say(view(hk(lambda q:clip(q,40,CX[2]+84,FL(1))),*V1),"Vote Cain!",60,1190,540,165,100,(CX[2]+46,b_(1)-6),V1))
@scene
def d5(): put("d5",view(hk(lambda q:man(clip(q,57,CX[2]+96,FL(1),half=True),F("reakcijos",6),146,800,FL(1))),*V1))
# ================================================= 5. the theft: hands on the handles, the bag leaves the desk, the bag at his chest
def th(f,eyes_=(0,1,1),bag_=True,t=15.,lean_=0):
    UP[0]=True; im=house(t,RY[0],0,extra=((2,0,(bag_,0,eyes_,lean_),robw,True),)); return through(im,0,lambda q:f(q))
@scene
def e1(): put("e1",view(th(lambda q:putk(q,11,752,FL(0),.97)),*V0))
@scene
def e2(): put("e2",view(th(lambda q:_paint(putk(q,13,CX[2]+70,FL(0)),desk2),(1,1,1)),*V0))
def desk2(c): desk(c)
@scene
def e3():
    def f(q):
        p=rimmed(NA+"filipe_k3.png"); h,w=p.shape[:2]; k=.222; yd=b_(0)-5-DT; return _paint(_stick(q,p,k,14+72,14+404,CX[2]+64,yd+2),desk)
    put("e3",view(th(f,(.6,.05,.05),False,lean_=10),*V0))
@scene
def e4():
    def f(q):
        q=_paint(q,lambda c:(c.save(),c.translate(CX[2]+98,b_(0)-5-DT+4),c.scale(23,2.6),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.25,.12,.05,.55),c.fill())); q=_paint(putk(q,4,CX[2]+76,FL(0)),desk_low); return _paint(q,lambda c:([(c.move_to(x,b_(0)-5-DT-4),c.line_to(x,b_(0)-5-DT-12)) for x in (CX[2]+84,CX[2]+98,CX[2]+112)],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    put("e4",view(th(f,(.6,.05,.05),False),*V0))
def desk_low(c): desk(c)
@scene
def e5(): put("e5",view(th(lambda q:_paint(putk(q,8,CX[2]+98,FL(0)),desk),(.9,.05,1),False),*V0))
@scene
def e6(): put("e6",view(th(lambda q:putk(q,18,CX[2]+160,FL(0)),(.6,.05,.05),False),*V0))
# ================================================= 6. the mirror: he stays in the lift; then the camera goes in, and it is frame 0
def rides(y,who_,up=True,t=17.66,open_=0,bagdesk=False):
    UP[0]=up; im=house(t,y,open_,extra=((2,0,(bagdesk,0,(.9,.05,1),0),robw,True),)); im=inside(im,y,lambda q:who_(q,y+WH-2)); return im
def glass_(im,V,zr,m="",ruby=1.,bubble=False,ry=0):
    """V: what the glass shows of the house; zr: how big the mirror is (1 = held up; more = the camera is going into it)"""
    R=view(im,*V); C0=(540,620); M=cv2.getRotationMatrix2D((540,745),0,1)
    if ruby: R=at_(R.astype(np.float32),headm(m)[:,::-1],.80*zr*ruby,(1080-473,563),540,1150+ry) 
    base=skyb(); gx,gy=(GC[0]-120)*MK,(GC[1]-380)*MK; M=cv2.getRotationMatrix2D((gx,gy),MROT,zr); M[0,2]+=540-gx; M[1,2]+=745+(zr-1)*60-gy; p=cv2.warpAffine(bigm(),M,(1080,1920),flags=cv2.INTER_CUBIC); im=base*(1-p[...,3:])+p[...,:3]
    a=np.zeros((1920,1080),np.uint8); cv2.ellipse(a,(540,int(745+(zr-1)*60)),(int(GA*MK*zr),int(GB*MK*zr)),GT-MROT,0,360,1,-1); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.)[...,None]; im=im*(1-a)+R*a
    return bub(im,"Perfect.",40,1310,420,150,90,(470,1212)) if bubble else im
VM=(629,82,500)
@scene
def f1(): put("f1",glass_(rides(RY[0],lambda q,fl:putk(q,5,XC-45,fl,.97)),VM,1.,""))
@scene
def f2():
    y=RY[0]+40; put("f2",glass_(lift_lines(rides(y,lambda q,fl:putk(q,8,XC-36,fl,.97),False,open_=None),y,False),VM,1.,"E",bubble=True))
@S.once
def c8():
    """Cain with the bag: the bag of his sheet is duller, it gets the series' green"""
    p=cainp(8).copy(); a=np.maximum(p[...,3:],.05); c=p[...,:3]/a; m=((c[...,1]>c[...,2]+5)&(c[...,1]>c[...,0]+3)&(p[...,3]>.6)).astype(np.float32); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); _n,l,st_,_c=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.uint8)); m=m*(l==1+int(st_[1:,4].argmax())); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]; p[...,:3]=p[...,:3]*(1-m)+np.clip(c*np.float32((.74,.94,.50)),0,255)*a*m; lim=np.maximum(p[...,0],p[...,2])*.5+np.minimum(p[...,0],p[...,2])*.5; p[...,1]=np.where(m[...,0]>.1,p[...,1],np.minimum(p[...,1],lim)); return p
def back(y,open_):
    UP[0]=open_ is None; im=rob(house(.1,y,open_,skip=((2,0),)),5); return inside(im,y,lambda q:man(q,c8(),158,XC,y+WH-2))
@scene
def f3():
    y=RY[0]+26; put("f3",glass_(lift_lines(back(y,None),y,True),(604,15,430),1.72,"grin",ry=640))
@scene
def f4(): put("f4",view(back(RY[0],0),*V0))
CAP=[("1. Pradžia: tik viršutinis aukštas",[("a1","0,0 s","Cain meta krepšį pro duris"),("a2","0,2 s","Robotas pagauna"),("a3","0,5 s","„Guard this.“ Ruby čia nėra")]),
 ("2. Dantistas: vienintelis, kuris vagies NORI",[("b1","4,0 s","Otto kviečia vidun"),("b2","4,6 s","Pakelia grąžtą. Plaukai stačiomis"),("b3","5,1 s","Daužo mygtuką"),("b4","5,7 s","Liftas šauna. Otto nusivylė")]),
 ("3. Vale viską mato ir užgesina sau šviesą",[("c1","7,6 s","Vagis sustingsta kaip statula"),("c2","8,0 s","Vale jį vertina"),("c3","8,5 s","„Not impressed.“"),("c4","9,2 s","Spragt"),("c5","9,5 s","Tamsu. Vagis įsižeidė")]),
 ("4. Rankos paspaudimas: tarp lifto ir kambario yra durys",[("d1","10,4 s","Cain įbėga pro duris"),("d2","10,7 s","Ištempia jį per slenkstį"),("d3","11,0 s","Jis jau kambaryje"),("d4","11,3 s","„Vote Cain!“"),("d5","12,3 s","Bėga atgal pro tas pačias duris")]),
 ("5. Vagystė: rankos ant rankenų, krepšys kyla, krepšys prie krūtinės",[("e1","15,3 s","Įsėlina pro duris"),("e2","15,9 s","Siekia. Robotas žiūri, antena geltona"),("e3","17,1 s","Robotas užsimerkia. Rankos ant rankenų"),("e4","17,5 s","Krepšys pakyla nuo stalo"),("e5","17,9 s","Prie krūtinės. Robotas pramerkia akį"),("e6","18,6 s","Išeina pro duris")]),
 ("6. Veidrodis ir ciklas: jis lieka lifte",[("f1","20,9 s","Lifte, pirštas prie lūpų"),("f2","21,9 s","„Perfect.“ Liftas leidžiasi su juo"),("f3","22,9 s","Kamera lenda į veidrodį. Liftas grįžta su Cain"),("f4","23,6 s","Paskutinis kadras"),("a1","0,0 s","Pirmas kadras: ta pati vieta ir dydis")])]
def lapas():
    from PIL import Image,ImageDraw,ImageFont
    ft=lambda z,b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),z); W,H=400,711; RH=H+150; S_=Image.new("RGB",(30+6*(W+20)+10,90+RH*len(CAP)),(244,242,240)); d=ImageDraw.Draw(S_); d.text((30,20),"Going Up, pakeistos scenos v10: tik kadrai, filmas negeneruotas",font=ft(38),fill=(30,26,26))
    for r,(h,L) in enumerate(CAP):
        y=90+r*RH; d.text((30,y),h,font=ft(28),fill=(150,30,40))
        for i,(n,t,c) in enumerate(L):
            x=30+i*(W+20); S_.paste(Image.open(HERE+n+".png").convert("RGB").resize((W,H),Image.LANCZOS),(x,y+44)); d.rectangle((x,y+44,x+W,y+44+H),outline=(50,40,40),width=2); d.text((x,y+50+H),t,font=ft(21),fill=(30,26,26)); l="";ty=y+76+H
            for w in c.split():
                if d.textlength(l+" "+w,font=ft(19,False))>W: d.text((x,ty),l,font=ft(19,False),fill=(50,44,44)); ty+=23; l=w
                else: l=(l+" "+w).strip()
            d.text((x,ty),l,font=ft(19,False),fill=(50,44,44))
    S_.save(HERE+"Going_Up_perziura_v10.png"); print(S_.size)
if __name__=="__main__":
    if "lapas" in ARG_: lapas()
    else:
        for n,f in SC.items():
            if not ARG_ or n in ARG_ or n[0] in ARG_: f(); print(n,end=" ",flush=True)
