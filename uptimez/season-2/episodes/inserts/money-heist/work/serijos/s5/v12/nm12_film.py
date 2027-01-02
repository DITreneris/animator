"""Not Mine, round 3, on top of ../v11/nm11_film.py: Tomas's television on the wall of the casino; Cain falls out of the window onto the car.
   . /tmp/cv/env.sh; python3 nm12_film.py SHEET.png t,t,t | python3 nm12_film.py tv | python3 nm12_film.py bang"""
import sys; A12=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v11")
import nm11_film as N1; from nm11_film import *; R=N1.R; Q=R.Q; M3=R.M3; F=R.F; K_=N1.K_; _pt=R._pt; _st=R._st
NAUJI="/home/claude/ag/heist/serijos/nauji/"
# the new times: one reach and no second try (-.30 s), the peel starts half torn (-.07 s); the fall itself is 1.40 s in place of the .86 s with the hole
T.update(hole=15.00,lion=16.40,club=17.87,end=22.17); M3.SAY.update(open=T["club"]+2.60)
# ---------- the television of his own picture (nauji/src/kazino_tv_zalias.jpg)
SC_=(102,659,533,905); _wall11=N1.wall
@b.once
def tvpart():
    """wall, bracket, television and the low bottles out of his picture; its edge runs only over wallpaper, the curtain and the green counter"""
    g=cv2.resize(cv2.imread(NAUJI+"src/kazino_tv_zalias.jpg"),(1080,1920),interpolation=cv2.INTER_AREA).astype(np.float32); w=_wall11().astype(np.float32); m=np.zeros(g.shape[:2],np.float32)
    cv2.fillPoly(m,[np.int32([(46,600),(566,600),(566,900),(547,915),(547,1138),(46,1138)])],1.); m=cv2.GaussianBlur(m,(0,0),3.)
    for z in ((slice(700,900),slice(556,570)),): g+=(w[z]-g[z]).mean((0,1))*.9           # the two pictures differ by three grey levels
    return g,m[...,None]
@b.once
def green():
    """how much of the screen is seen, 0..1, and what the picture has there without its green: the frame's own ink and shade"""
    g,_=tvpart(); e=g[...,1]-np.maximum(g[...,0],g[...,2]); k=np.clip((e-14)/150.,0,1); k[:620]=0; k[940:]=0; k[:,:80]=0; k[:,560:]=0; c=g.copy(); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])); return k[...,None],c
def wall():
    g,m=tvpart(); w=_wall11().astype(np.float32); return w*(1-m)+g*m
N1.wall=b.once(wall)
WIDE12=((48,1221.,124.),(0,124,1080)); NEAR12=((71,1221.,84.),(358,297,602))
@b.once
def screen12(near):
    x0,y0,x1,y1=SC_; W,H=(x1-x0)*3,(y1-y0)*3; at_,(x,y,w)=NEAR12 if near else WIDE12; q=live(at_=at_,key_="tv%d"%near).q; h=int(w*H/W); p=cv2.resize(q[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    def f(c):
        c.rectangle(30,28,300,104); fill(c,(.88,.12,.14)); c.arc(78,80,18,0,7); c.set_source_rgb(1,1,1); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(84); c.move_to(116,110); c.show_text("LIVE")
        c.set_source_rgba(1,1,1,.05); c.move_to(0,0); c.line_to(430,0); c.line_to(210,H); c.line_to(0,H); c.close_path(); c.fill()
    p=_pt(p,f,1); e=np.minimum(np.minimum(np.arange(W)[None,:],np.arange(H)[:,None]*1.),W); p*=(1-.42*np.exp(-e/9.))[...,None]                                          # the frame's own shade on the glass
    return cv2.resize(p,(W//3,H//3),interpolation=cv2.INTER_AREA)
def office(im,near):
    k,c=green(); x0,y0,x1,y1=SC_; o=im.copy(); p=np.zeros_like(im); p[y0-6:y1+6,x0-6:x1+6]=cv2.copyMakeBorder(screen12(near),6,6,6,6,cv2.BORDER_REPLICATE); tv=c*(1-k)+p*k; z=slice(y0-8,y1+8),slice(x0-8,x1+8); o[z]=tv[z]; return o
N1.office=office; N1.LX,N1.LY=SC_[0]+78/3.,SC_[1]+80/3.; N1.LOOK["tv"]=(-9.5,-1.2)
def side(s,t,x,y,w,h,size,tip,bx,side="b"):
    """the same bubble with its tail on the side of the box: his mouth is level with it"""
    def f(c):
        r=24; c.new_path(); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.arc(x+w-r,y+r,r,1.5*math.pi,0); c.line_to(x+w,bx-17); c.line_to(*tip); c.line_to(x+w,bx+17); c.arc(x+w-r,y+h-r,r,0,.5*math.pi); c.arc(x+r,y+h-r,r,.5*math.pi,math.pi); c.close_path(); c.set_line_join(1); c.set_source_rgb(1,.995,.96); c.fill_preserve(); c.set_source_rgb(.07,.05,.08); c.set_line_width(6); c.stroke()
        c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    s.q=_pt(s.q,f,1); return s
def bub12(s,t,a,z,text,*q):
    old=R.say; R.say=side
    try: return R.bub(s,t,a,z,text,222,946,396,120,67,(757,990),1002)
    finally: R.say=old
N1.bub=bub12
# ---------- Cain: too far, out, down, BANG on the car behind the thief
WH=((471.75,882.75),(1371.75,882.75))
@b.once
def parts():
    """film 4's car in its parts (patikra_4/pataisymai_4b.py): the body, the wheels that stay on the road, the bonnet over the tyre"""
    d=R.Q.K8.carp("dent"); Y,X=np.mgrid[:d.shape[0],:d.shape[1]].astype(np.float32); w=np.zeros(d.shape[:2],np.float32)
    for x,y in WH: w=np.maximum(w,np.clip(135.5-np.hypot(X-x,Y-y),0,1))
    red=np.clip((d[...,2]-np.maximum(d[...,0],d[...,1])-26)/40,0,1)*(Y<800)*(w>0); red=cv2.GaussianBlur(cv2.dilate(red.astype(np.float32),np.ones((5,5),np.uint8)),(0,0),.8)*w; ty=np.float32((18,13,16)); lo=w*(Y<947)
    wl=d*w[...,None]; wl[...,:3]=wl[...,:3]*(1-red[...,None])+ty*(w*red)[...,None]; return dict(body=(d*(1-w[...,None])+np.dstack([lo[...,None]*ty,lo])).astype(np.float32),over=(d*red[...,None]).astype(np.float32),wheels=wl.astype(np.float32))
def car(s,dy,a):
    hx,hy=958.,800.; X,Y=X0,Y0+(hy-1010)*.40; p=parts(); s.tint=(.80,.75,.73)
    for q,d_,r_ in ((R.Q.K8.carp("back"),dy,a),(p["body"],dy,a),(p["wheels"],0,0),(p["over"],dy,a)): s.st(q,.40,hx,hy,X,Y+d_,r_)
    s.tint=None; return s
LAND=.60; SECOND=.43                                               # the two hits are .43 s apart, as in G1_bang.wav
def spring(v,A): return 0. if v<0 else A*(v/.05 if v<.05 else math.exp(-(v-.05)*6.)*math.cos((v-.05)*19))
def dipc(u): v=u-LAND; return spring(v,11.)+spring(v-SECOND,4.)
STAND=True                                                         # contact poses are stand-ins until Tomas's sheet is here (nauji/cain_bang_1..8.png)
FIST=dict(s13=(284,176),s14=(300,158),s15=(300,157),s16=(290,173))
def cain_(s,n,x,y,rot): s.tint=(.90,.86,.86); R.M3.st_rot(s,R.Q.K8.pic("cain_"+n),.375,FIST[n],x,y,rot); s.tint=None
LX_,LY_=303,1361                                                   # his belly on the door's top edge, between the wheel and the back seat
def bang(t):
    u=t-T["hole"]; v=u-LAND; d=dipc(u); a=-.16*d if v>=0 else 0.
    def mk(s): s.pt(lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.055,.11,.75),c.fill())); return s
    def base(s): mk(s); s.q=dusk(s.q,(.80,.75,.73)); return s
    s=still("R4d/b12",base,8,962,408); car(s,d,a); rag(s)
    if 0<=v<.10: star(s,LX_-2,LY_-6+d,v)
    if v>=0:                                                        # he lies on the car: first thrown up with it, then down for good
        hop=-15*4*(w:=cl((v-.10)/(SECOND-.10)))*(1-w) if v<SECOND else 0.
        n,rot=("s16",5) if v<.13 else ("s15",3) if v<SECOND else ("s13",-2); under(s,LX_,LY_+d) if hop>-3 else None; cain_(s,n,LX_,LY_+d+hop,rot)
    elif u>=.20:
        p=(u-.20)/(LAND-.20); cain_(s,"s13" if p<.34 else "s14" if p<.67 else "s15",205+(LX_-205)*p,1222+(LY_-1222)*p**1.9,-6+11*p)
    k_="lift"; pl=CURL
    if v>=.05: k_,pl="half",.34 if v<.13 else .40 if v<SECOND+.03 else .46
    hopf=0. if v<.03 else -17*4*(w:=cl((v-.03)/.27))*(1-w) if v<.30 else -5*4*(w:=cl((v-SECOND-.03)/.17))*(1-w)
    rt=0 if v<0 else at([(0,2),(.07,-7),(.17,6),(.27,-3),(.36,0),(SECOND+.03,2),(SECOND+.13,0)],v)[1]
    s.tint=MOON; lifted(s,rt,k_,pl,None,(d if v>=0 else 0)+hopf); s.tint=None
    if u<.20: R.Q.K8.out8(s,"s14",197+(u>=.07)*2,-48+(0,13,26)[min(2,int(u/.067+.01))])
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; F.lens205(s,x-1,HOLE,.60,1.9); s.tint=None; return s
def star(s,x,y,v):
    """one flat star of the hit behind him, two drawings"""
    k=1. if v<.06 else 1.16; A=np.linspace(math.pi,2*math.pi,15); q=[(1. if i%2==0 else .56)*(1.12 if i in (2,6,8,12) else 1.) for i in range(15)]
    def f(c):
        c.new_path(); [c.line_to(x-8+92*k*m*math.cos(a),y+2+104*k*m*math.sin(a)) for a,m in zip(A,q)]; c.close_path(); c.set_line_join(1); c.set_source_rgb(1,.88,.42); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
        c.new_path(); [c.line_to(x-8+58*k*m*math.cos(a),y+2+64*k*m*math.sin(a)) for a,m in zip(A,q)]; c.close_path(); c.set_source_rgb(1,.98,.86); c.fill()
    return s.pt(f)
def under(s,x,y):
    """the shade where he lies on the door"""
    return s.pt(lambda c:(c.save(),c.translate(x-4,y+3),c.scale(58,6.5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.10,.01,.05,.55),c.fill()))
def lion(t):
    """the hit has torn it half off already; it drops at once; then nothing moves"""
    u=t-T["lion"]; st,pl=at([(0,"half",.50),(.10,"half",.60),(.167,"half",.72),(.233,"gone",None)],u)[1:]; ey=at([(0,None),(.10,(-2,-5)),(.233,(-3,4)),(.36,(-6,9)),(.59,(-4,6)),(.66,None)],u)[1]; s=live(t,st,pl,ey,Q.LV9,"v"); v=u-.233
    if 0<=v<.40: _,(bx,by,z)=R.Q.K8.liftpic("gone",None); k,px,py,x,y,_=R.Q.vieta9("kelia"); P=R.Q.K8.D2.sticker(z*k*s.k,wet=True); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,x+(bx-px)*k+3+36*v,y+(by-py)*k+5+70*v+560*v*v,-25-330*v)
    N1.N.live(s)
    if int(u*30)%30>=18: s.q=_pt(s.q,lambda c:(c.arc(139,292,15.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    return s
FN.update(hole=bang,lion=lion); frame=F.frame
def shown(f): R.NOW.update(q=f,f=10**6); return frame(f)
if __name__=="__main__" and A12 and A12[0].endswith(".png"):
    w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
    for x in A12[1].split(","): a=cv2.resize(shown(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
    L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A12[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))

def sheet(name,cells,w,head,extra=None,foot=None):
    from PIL import Image,ImageDraw,ImageFont
    fo=lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); h=w*16//9; n=len(cells); wd=12+n*(w+12)+(282 if extra else 0); S=Image.new("RGB",(wd,46+h+50+(44 if foot else 0)),(20,22,32)); g=ImageDraw.Draw(S)
    for i,(t,tt) in enumerate(cells):
        x=12+i*(w+12); z=head
        while g.textlength(tt,font=fo(z))>w-4: z-=1
        g.text((x+2,12),tt,font=fo(z),fill=(255,226,110)); S.paste(Image.fromarray(cv2.resize(shown(int(round(t*30))),(w,h),interpolation=cv2.INTER_AREA)[...,::-1]),(x,46)); g.text((x+2,46+h+10),("%.2f s"%t).replace(".",","),font=fo(head-3),fill=(200,205,220))
    if extra: x=12+n*(w+12); g.text((x+2,12),"270 px",font=fo(head),fill=(255,226,110)); S.paste(Image.fromarray(cv2.resize(shown(int(round(extra*30))),(270,480),interpolation=cv2.INTER_AREA)[...,::-1]),(x,46))
    if foot: g.text((14,46+h+50),foot,font=fo(head-2),fill=(255,150,140))
    S.save(R.OUTD+name); print(name,S.size)
if A12==["tv"]: sheet("Kazino_TV.png",((17.97,"1 Krepšys gyvai"),(18.60,"2 Pamato liūtą"),(19.40,"3 Kortos ant stalo"),(20.80,"4 We're open.")),540,24,18.60)
if A12==["bang"]: sheet("Cain_BANG.png",((14.97,"1 Siekia krepšio"),(15.13,"2 Persisveria per toli"),(15.33,"3 Iškrenta"),(15.53,"4 Krenta"),(15.67,"5 BANG!*"),(15.80,"6 Visi pašoka*"),(16.27,"7 Lieka gulėti*"),(16.83,"8 Lipdukas nukrinta, liūtas")),360,19,None,"* Laikinos Cain pozos: laukiam naujų piešinių (smūgis, guli, šypsosi kamerai).")
if A12==["laikai"]: import json; json.dump(dict(total=T["end"],was=22.0,shots=[[a,round(T[a],2),round(z,2)] for a,z in zip(list(T)[:-1],list(T.values())[1:])],fall=dict(tips=15.0,out=15.2,hit=15.6,second_hit=16.03,sticker_tears=15.65,sticker_drops=16.63,lion_still=17.06,line=round(T["club"]+2.46,2),chip=round(T["club"]+3.5,2))),open(R.OUTD+"Not_Mine_3.json","w"),indent=1)
