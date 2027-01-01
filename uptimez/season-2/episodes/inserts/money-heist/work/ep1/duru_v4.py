"""the club's double door as a real thing (Tomas 1 Jan 08:06: the opening and the reveal look cheap).
World units = screen px at z 0 (the door's plane); z grows into the club. front(): from the street, he is a silhouette; back(): from inside, he is lit."""
import sys,math; 
import film_v6 as F
import cv2,cairo,numpy as np
F.cairo=cairo; F.INK=A_INK if "A_INK" in globals() else (.16,.11,.09)
from film_v6 import A,K,V,G,X,cell,place,surf,over,fs,W,H,cam,bub,wall
FO=1500.; VY=930.; X0,X1,TOP,FL=130.,950.,330.,1500.; D=930.; HW=(X1-X0)/2
YAW=[0.,540.,0.,540.]                                                  # the camera turned about (x,z)
def pr(x,y,z,cz=0,cx=0):
    if YAW[0]:
        r=math.radians(YAW[0]); dx,dz=x-YAW[1],z-YAW[2]; x=YAW[3]+math.cos(r)*dx+math.sin(r)*dz; z=-math.sin(r)*dx+math.cos(r)*dz
    s=FO/max(40.,FO+z-cz); return 540+(x-540-cx)*s,VY+(y-VY)*s,s
def quad(tex,P,im,sh=None):
    """tex (h,w,3|4) onto four screen points tl tr br bl, over im"""
    h,w=tex.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(P)); t=tex if tex.shape[2]==4 else np.dstack([tex,np.ones((h,w),np.float32)]); t=t.astype(np.float32)
    if sh is not None: t=np.dstack([t[...,:3]*sh,t[...,3]])
    r=cv2.warpPerspective(t,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); return im*(1-r[...,3:])+r[...,:3]
def steps(m,lv): 
    """flat tones with a clear edge instead of a gradient; lv: (threshold, value) rising"""
    o=np.full_like(m,lv[0][1]); 
    for a,v in lv[1:]: o=np.where(m>a,np.float32(v),o)
    return cv2.GaussianBlur(o.astype(np.float32),(0,0),1.1)
WB_={}
def wob(im,seed=0,amp=3.6,boil=1.3):
    """ruler lines become hand lines: one bend that stays, a little of it new in every drawing"""
    def f(s,a,cell):
        if (s,cell) not in WB_: r=np.random.default_rng(s); WB_[(s,cell)]=[cv2.resize(cv2.GaussianBlur(r.normal(size=(H//cell+3,W//cell+3)).astype(np.float32),(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC) for _ in (0,1)]
        return [v*a*1.9 for v in WB_[(s,cell)]]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); a,b=f(900,amp,210),f(901+seed%4,boil,120); return cv2.remap(im.astype(np.float32),xx+a[0]+b[0],yy+a[1]+b[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def smooth(x): x=min(1,max(0,x)); return x*x*(3-2*x)
# ---- textures
def door_tex():
    d=A.door()[150:1690].astype(np.float32).copy(); h,w=d.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    lit=np.where(xx%180<34,1.16,np.where(xx%180>150,.80,.98))*np.where(yy<90,.72,1.); red=(d[...,2]-d[...,1]>25)&(d[...,1]<60); d[red]*=lit[red][:,None]
    s,c=F.cairo.ImageSurface(0,w,h),None; c=F.cairo.Context(s)
    for a in (0,540):                                                          # brass edge, a kick plate with rivets, hinges
        x=a+(14 if a==0 else 526); y_=(540 if a==0 else a); c.move_to(y_,14); c.line_to(x,14); c.line_to(x,h-14); c.line_to(y_,h-14); c.set_source_rgb(*F.INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(.80,.57,.20); c.set_line_width(9); c.stroke()
        c.rectangle(a+34,h-215,472,180); c.set_source_rgb(.78,.54,.18); c.fill(); [(c.move_to(a+x,h-215),c.line_to(a+x+w_,h-215),c.line_to(a+x+w_-60,h-35),c.line_to(a+x-60,h-35),c.close_path(),c.set_source_rgb(.95,.76,.36),c.fill()) for x,w_ in ((170,70),(262,22))]; c.rectangle(a+34,h-215,472,180); c.set_source_rgb(*F.INK); c.set_line_width(9); c.stroke()
        for x in (60,270,480):
            for y in (h-190,h-60): c.arc(a+x,y,8,0,7); c.set_source_rgb(.36,.22,.06); c.fill()
    s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).astype(np.float32); return d*(1-a[...,3:]/255)+a[...,:3]
def carpet(n=1000):
    s=F.cairo.ImageSurface(0,n,n); c=F.cairo.Context(s); c.set_source_rgb(.44,.065,.115); c.paint(); q=250
    for i in range(-1,n//q+1):
        for j in range(-1,n//q+1):
            x,y=i*q+(j%2)*q/2+q/2,j*q+q/2; c.move_to(x,y-88); c.line_to(x+88,y); c.line_to(x,y+88); c.line_to(x-88,y); c.close_path(); c.set_source_rgb(.38,.05,.10); c.fill()
    s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(n,n,4)[...,:3].astype(np.float32).copy()
S={}
def tx():
    if S: return S
    d=door_tex(); S["L"],S["R"]=d[:,:540],d[:,540:]; S["C"]=carpet(); S["W"]=V.plate("5_zenklas")[:1300].astype(np.float32)
    S["brick"]=wall()*.62
    r=V.plate("1_durys").astype(np.float32); S["room0"]=r
    return S
def pool(im): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); return im*steps(np.exp(-(((xx-540)/620)**2+((yy-980)/760)**2)),((0,.60),(.30,.80),(.62,1.02)))[...,None]
def dad_small(im,n=1,k=1.10,y=735):
    q,ox,oy=F.dadp("dad16",n,k); q=cv2.copyMakeBorder(q[:506],0,90,0,0,cv2.BORDER_REPLICATE); t=int(np.where((q[...,3]>.5).any(1))[0][0]); return place(im,q,k,ox,y-t*k)
def room(g=1,n=1):
    """the whole casino as he first sees it: Dad in the middle, small, his cards; the guests round him"""
    k=("room",g,n)
    if k not in S:
        tx(); im=pool(S["room0"].copy()); a=G.cut("bar_%d"%g)
        im=im
        p=G.cut("poker_%d"%g); p=np.dstack([p[...,:3]*(p[...,3:]/255),p[...,3]/255]).astype(np.float32); m=p.copy(); m[:,315:690]=0; im=place(im,m,1.,0,104)
        b0=im.copy(); im=dad_small(im,n,1.30,705); im=b0+(im-b0)*np.float32((.90,.93,.95)) if 0 else im; im=V.front(im,S["room0"]*.92,1383,1409); S[k]=im
    return S[k]
def dadcell(lid,n=1):
    """the card pose; lid: he looks down at his cards (the lids of pose 16)"""
    q=cell("dad16",n).copy()
    if lid: m=np.zeros(q.shape[:2],np.float32); m[138:190,238:388]=1; m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; q=q*(1-m)+cell("dad16",16)*m
    return cv2.copyMakeBorder(q[:506],0,90,0,0,cv2.BORDER_REPLICATE)
CY=1090.; DY=790.
def dad_bg(z,g=1):
    tx(); k="nodad%d"%g
    if k not in S: im=pool(S["room0"].copy()); p=G.cut("poker_%d"%g); p=np.dstack([p[...,:3]*(p[...,3:]/255),p[...,3]/255]).astype(np.float32); p[:,315:690]=0; S[k]=place(im,p,1.,0,104)
    A_=np.float32([[z,0,540-540*z],[0,z,900-CY*z]]); return cv2.warpAffine(S[k].astype(np.float32),A_,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def dad_front(im,z):
    A_=np.float32([[z,0,540-540*z],[0,z,900-CY*z]]); t=cv2.warpAffine((S["room0"]*.92).astype(np.float32),A_,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X_=(xx-540)/z+540; Y_=(yy-900)/z+CY; m=np.clip((Y_-(1383+26*((X_-540)/540)**2))*z+.5,0,1)[...,None]; return np.clip(im*(1-m)+t*m,0,255)
def dad_close(z=1.8,lid=False,n=1):
    """the same room nearer: Dad, the table, the chips and the guests all grow together"""
    im=dad_bg(z); q=dadcell(lid,n); _,ox,_=F.dadp("dad16",n,1.30); t=int(np.where((cell("dad16",n)[...,3]>.5).any(1))[0][0]); oy=DY-t*1.30; return dad_front(place(im,q,1.30*z,ox*z+540-540*z,oy*z+900-CY*z),z)
def dad_aim(z,da):
    """the big aiming picture in the same place and size"""
    s=.98*1.30*z/(652/231); im=dad_bg(z); q=cv2.copyMakeBorder(da,0,500,0,0,cv2.BORDER_REPLICATE); return dad_front(place(im,q,s,540-1288*s,(DY-CY)*z+900-140*s),z)
def face13():
    """his smile dies first, the arms are still out: pose 13 with the head of 14"""
    if "f13" not in S:
        a,b=cell("durys",13).copy(),cell("durys",14); h,w=a.shape[:2]; b=cv2.warpAffine(b,np.float32([[1,0,HX],[0,1,HY]]),(w,h)); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(HEAD)],1); mf=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; S["f13"]=a*(1-mf)+b*mf
    return S["f13"]
HX,HY=6,-7; HEAD=((235,0),(375,0),(375,112),(349,124),(330,146),(300,146),(284,138),(262,124),(235,110))
def box(im,cz,cx,g=1,n=1,dark=1.):
    """the club behind the door's plane: back wall, side walls, carpet, ceiling"""
    t=tx(); P=lambda x,y,z:pr(x,y,z,cz,cx)[:2]; near=max(0.,cz-FO+90)
    w=1080*.90; h=1920*.90; x=540-w/2; yb=1500.; rm=room(g,n)*dark; im=quad(rm,[P(x,yb-h,D),P(x+w,yb-h,D),P(x+w,yb,D),P(x,yb,D)],im)
    im=quad(t["C"]*.78*dark,[P(-60,FL,D),P(1140,FL,D),P(1140,FL,near),P(-60,FL,near)],im)
    for a in (-1,1):
        x=540-HW-34 if a<0 else 540+HW+34; T=t["W"][:,:640]*(.46*dark); T=T if a<0 else T[:,::-1]; im=quad(T if a<0 else T,[P(x,yb-h,near),P(x,yb-h,D),P(x,yb,D),P(x,yb,near)] if a<0 else [P(x,yb-h,D),P(x,yb-h,near),P(x,yb,near),P(x,yb,D)],im)
    return im
def leaf(im,a,th,cz=0,cx=0,inside=False,warm=0.,z0=0.):
    """one leaf turned th degrees about its hinge; a -1 left, 1 right"""
    t=tx(); r=math.radians(th); sg=-1 if inside else 1; hx=X0 if a<0 else X1; fx=hx-a*HW*math.cos(r); fz=z0+sg*HW*math.sin(r); P=lambda x,y,z:pr(x,y,z,cz,cx)[:2]
    if FO+min(z0,fz)-cz<60: return im
    tex=(t["L"] if (a<0) else t["R"]); sh=(.80-.42*math.sin(r)) if not inside else (.62+.25*math.sin(r)); u=np.linspace(0,1,540,dtype=np.float32); u=u if a<0 else u[::-1]; u=np.where(u>.93,1.15,np.where(u>.74,.45,0.)).astype(np.float32); T=tex*sh+tex*(warm*u)[None,:,None]*np.float32((.35,.75,1.25))
    q=[P(hx,TOP,z0),P(fx,TOP,fz),P(fx,FL,fz),P(hx,FL,z0)]; q=q if a<0 else [q[1],q[0],q[3],q[2]]; im=quad(T,q,im)
    if th>2:                                                                    # the thickness of the free edge
        ex,ez=fx+a*26*math.sin(r)*(1 if inside else 1)*-1*(-1 if inside else -1)*-1,fz+sg*26*math.cos(r); g,c=surf(); [c.line_to(*p) for p in (P(fx,TOP,fz),P(ex,TOP,ez),P(ex,FL,ez),P(fx,FL,fz))]; c.close_path(); v=.45+.5*min(1,warm); c.set_source_rgb(.86*v,.60*v,.26*v); c.fill_preserve(); c.set_source_rgb(*F.INK); c.set_line_width(4); c.stroke(); im=over(im,g)
    return im
def front(th,pose=None,cz=0,cx=0,g=1,n=1,sil=1.,dy=0,k=1.40,glow=1.,seed=0):
    """from the street: the door opens away from us, he is dark against the light"""
    t=tx(); im=cv2.warpAffine(t["brick"],np.float32([[1,0,0],[0,1,0]]),(W,H)).astype(np.float32)*np.float32((1.15,.95,.85)); P=lambda x,y,z:pr(x,y,z,cz,cx)
    s_=P(540,VY,0)[2]; im=cv2.warpAffine(im,np.float32([[s_,0,540-(540+cx)*s_],[0,s_,VY-VY*s_]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    o=math.sin(math.radians(min(90,th))); gap=1-math.cos(math.radians(th))
    # pavement
    yf=P(0,FL,0)[1]; im[int(max(0,min(H,yf))):]=(70,46,38)
    if yf<H:
        s,c=surf(); c.set_source_rgb(.10,.10,.17); c.set_line_width(5)
        for x in range(-900,2100,260): a=P(x,FL,0); b=P(x,FL,-1000); c.move_to(a[0],a[1]); c.line_to(b[0],b[1]); c.stroke()
        for z in (-120,-300,-560): a=P(0,FL,z); c.move_to(0,a[1]); c.line_to(W,a[1]); c.stroke()
        im=over(im,s)
    # the club through the opening
    if th>.5:
        b=box(np.zeros((H,W,3),np.float32),cz,cx,g,n); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([P(X0,TOP,0)[:2],P(X1,TOP,0)[:2],P(X1,FL,0)[:2],P(X0,FL,0)[:2]])],1); m=m[...,None].astype(np.float32); im=im*(1-m)+b*m
    im=leaf(im,-1,th,cz,cx,warm=glow*min(1,th/14)); im=leaf(im,1,th,cz,cx,warm=glow*min(1,th/14))
    # architrave: dark stone and a brass line
    s,c=surf(); a,b=P(X0,TOP,0),P(X1,FL,0); w=64*a[2]
    for lw,col in ((w,(.13,.07,.09)),(10*a[2],F.GOLD if hasattr(F,"GOLD") else (.83,.62,.24))):
        d=w/2; c.move_to(a[0]-d,b[1]); c.line_to(a[0]-d,a[1]-d); c.line_to(b[0]+d,a[1]-d); c.line_to(b[0]+d,b[1]); c.set_source_rgb(*F.INK); c.set_line_width(lw+12*a[2]); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    im=over(im,s)
    # the light: a wedge on the pavement, a bloom round the gap
    if th>.5:
        w=HW*gap; s,c=surf(); q=[P(540-w,FL,0),P(540+w,FL,0),P(540+w*1.9+60,FL,-1050),P(540-w*1.9-60,FL,-1050)]; c.move_to(*q[0][:2]); [c.line_to(*p[:2]) for p in q[1:]]; c.close_path(); c.set_source_rgba(1,1,1,1); c.fill(); m=A.arr(s)[...,3].astype(np.float32)/255; m=m[...,None]; im=im*(1-m)+(im*.55+np.float32((62,118,178)))*m
        pass
    im=wob(im,seed)
    if pose is not None:
        q=cell("durys",pose); al=q[...,3]>.5; yb=int(np.where(al.any(1))[0][-1]); xm=np.where(al.any(0))[0]; xm=(xm[0]+xm[-1])/2; fz=-170; p=P(540,FL,fz); kk=k*p[2]
        L=cv2.warpAffine(q,np.float32([[kk,0,p[0]-xm*kk],[0,kk,p[1]-yb*kk+dy]]),(W,H),flags=cv2.INTER_LINEAR); al=L[...,3:]
        sd=cv2.warpAffine(q[...,3],np.float32([[kk*1.15,0,p[0]-xm*kk*1.15],[0,-kk*.62,p[1]+yb*kk*.62-6]]),(W,H)); im=im*(1-.72*min(1,.25+o)*cv2.GaussianBlur(sd,(0,0),1.)[...,None])
        rim=np.clip(al-cv2.erode(al[...,0],np.ones((9,9),np.uint8))[...,None],0,1); dk=al*np.float32((34,17,24)); lit=rim*np.float32((70,165,255))*min(1,th/12)*.95; im=im*(1-al)+dk*(1-rim*min(1,th/12)*.9)+lit
    return np.clip(im,0,255)
def push(th,hx=640,hy=905,k=2.05,pose=10,lean=0.,give=1.,seed=0,sq=0.):
    """from the side: his palm lies on the leaf and goes with it; th: how far the door has given"""
    t=tx(); YAW[:]=[38.,760.,0.,900.]; cz=120; P=lambda x,y,z:pr(x,y,z,cz,0); im=np.zeros((H,W,3),np.float32)+np.float32((70,46,38))
    br=t["brick"]*np.float32((1.2,1.,.9)); im=quad(br,[P(-2200,-700,0)[:2],P(X0,-700,0)[:2],P(X0,FL,0)[:2],P(-2200,FL,0)[:2]],im); im=quad(br,[P(X0,-1800,0)[:2],P(X1+400,-1800,0)[:2],P(X1+400,TOP,0)[:2],P(X0,TOP,0)[:2]],im); im=quad(br,[P(X1,-700,0)[:2],P(X1+620,-700,0)[:2],P(X1+620,FL,0)[:2],P(X1,FL,0)[:2]],im)
    s,c=surf(); c.new_path()
    c.set_source_rgb(.10,.10,.17); c.set_line_width(6)
    for x in range(-1500,1700,260): a,b=P(x,FL,0),P(x,FL,-900); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke()
    for z in (-130,-330,-620): a,b=P(-1500,FL,z),P(X1+500,FL,z); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke()
    im=over(im,s)
    if th>.3: b=box(np.zeros((H,W,3),np.float32),cz,0); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([P(X0,TOP,0)[:2],P(X1,TOP,0)[:2],P(X1,FL,0)[:2],P(X0,FL,0)[:2]])],1); m=m[...,None].astype(np.float32); im=im*(1-m)+b*m
    lr=min(1,th/14); im=leaf(im,1,th*.55,cz,0,warm=lr); im=leaf(im,-1,th,cz,0,warm=lr)
    s,c=surf(); 
    for lw,col in ((62,(.13,.07,.09)),(10,(.83,.62,.24))):
        d=32; [c.line_to(*P(x,y,0)[:2]) for x,y in ((X0-d,FL),(X0-d,TOP-d),(X1+d,TOP-d),(X1+d,FL))]; c.set_source_rgb(*F.INK); c.set_line_width(lw+12); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    im=over(im,s)
    r=math.radians(th); u=.86; hp=P(X0+2*0+HW*u*math.cos(r),hy,HW*u*math.sin(r))                # the point of the leaf under his palm
    if th>.3:
        s,c=surf(); w=HW*(1-math.cos(r))+min(10,th*2)+th*3; [c.line_to(*P(x,FL,z)[:2]) for x,z in ((540-w*.6,0),(540+w*.6,0),(540+w*2.4,-900),(540-w*4.2,-900))]; c.close_path(); c.set_source_rgba(1,1,1,1); c.fill(); m=(A.arr(s)[...,3].astype(np.float32)/255)[...,None]; im=im*(1-m)+(im*.55+np.float32((62,118,178)))*m
        pass
    q=cell("durys",pose); al=q[...,3]>.5; yb=int(np.where(al.any(1))[0][-1]); xh=int(np.where(al[90:230].any(0))[0][-1]); yh=150; kk=k; ox=hp[0]-xh*kk+10; oy=hp[1]-yh*kk
    im=wob(im,seed); s,c=surf(); c.save(); c.translate(ox+305*kk,oy+yb*kk-6); c.scale(1,.12); c.arc(0,0,230,0,7); c.restore(); c.set_source_rgba(.03,.03,.08,.55); c.fill(); im=over(im,s)
    M=cv2.getRotationMatrix2D((305,yb),-lean,1.); M=M@np.float32([[1+sq*.6,0,-305*sq*.6],[0,1-sq,yb*sq],[0,0,1]]); q=cv2.warpAffine(q,M,(q.shape[1],q.shape[0])); L=cv2.warpAffine(q,np.float32([[kk,0,ox],[0,kk,oy]]),(W,H),flags=cv2.INTER_CUBIC); L=np.clip(L,0,255); L[...,3]=np.clip(L[...,3],0,1); al=L[...,3:]; xx=np.mgrid[0:H,0:W][1].astype(np.float32); yy=np.mgrid[0:H,0:W][0].astype(np.float32); w=(np.clip((xx-hp[0]+150+.18*(yy-900))/3,0,1)[...,None]*.9 if th>6 else np.zeros((H,W,1),np.float32)); L[...,:3]*=np.float32((.86,.84,.84))*(1-w)+w*np.float32((.80,1.0,1.16)); im=im*(1-al)+L[...,:3]
    YAW[0]=0.; return np.clip(im,0,255)
def street():
    if 'st' not in S: b,*_=F.R.fpv(3,10); b=np.clip(b,0,255).astype(np.uint8); y8=(b.min(2)>150).astype(np.uint8); y8[700:]=0; n,l,st,ce=cv2.connectedComponentsWithStats(y8); B=sorted([i for i in range(1,n) if st[i,4]>300],key=lambda i:-st[i,4]); print('moons',[(tuple(ce[i].astype(int)),int(st[i,4])) for i in B]); m=np.isin(l,B[1:]).astype(np.uint8)*255; b=cv2.inpaint(b,cv2.dilate(m,np.ones((61,61),np.uint8)),9,cv2.INPAINT_TELEA); S['st']=cv2.GaussianBlur(b,(0,0),4).astype(np.float32)
    return S['st']
def back(th,pose=12,cz=0,k=1.9,t_=0.,seed=0):
    """from inside: the leaves come towards us, the night behind him, the club's light on him"""
    t=tx(); Z=330.; P=lambda x,y,z:pr(x,y,z,cz,0); im=np.zeros((H,W,3),np.float32)
    w=street(); a=P(X0-120,TOP-200,Z+500); b=P(X1+120,FL+330,Z+500); im=quad(w,[a[:2],(b[0],a[1]),b[:2],(a[0],b[1])],im)
    # the wall round the doorway: the club's own paper, brass rail
    wl=quad(t["W"]*.62,[P(-500,-620,Z)[:2],P(1580,-620,Z)[:2],P(1580,FL,Z)[:2],P(-500,FL,Z)[:2]],np.zeros((H,W,3),np.float32)); a,b=P(X0,TOP,Z),P(X1,FL,Z); m=np.ones((H,W,1),np.float32); m[int(a[1]):int(b[1]),int(a[0]):int(b[0])]=0; im=im*(1-m)+wl*m
    im=quad(t["C"]*.80,[P(-700,FL,Z)[:2],P(1780,FL,Z)[:2],P(1780,FL,-1150)[:2],P(-700,FL,-1150)[:2]],im)
    s,c=surf(); c.move_to(a[0]-22,b[1]); c.line_to(a[0]-22,a[1]-22); c.line_to(b[0]+22,a[1]-22); c.line_to(b[0]+22,b[1]); c.set_source_rgb(*F.INK); c.set_line_width(56); c.stroke_preserve(); c.set_source_rgb(.20,.09,.07); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgb(.83,.62,.24); c.set_line_width(9); c.stroke(); im=over(im,s)
    im=leaf(im,-1,th,cz,0,True,.35,Z); im=leaf(im,1,th,cz,0,True,.35,Z)
    im=wob(im,seed)
    if pose is None: q=None
    if pose is None: gx=steps(np.exp(-(((np.mgrid[0:H,0:W][1]-540)/640)**2+((np.mgrid[0:H,0:W][0]-900)/900)**2)).astype(np.float32),((0,.25),(.38,.62),(.66,1.)))[...,None]*m+.88*(1-m); return np.clip(im*(.62+.45*gx),0,255)
    q=face13() if pose==113 else cell("durys",pose); al=q[...,3]>.5; yb=int(np.where(al.any(1))[0][-1]); xm=(xm_:=np.where(al[int(yb*.35):int(yb*.5)].any(0))[0])[[0,-1]].mean(); p=P(540,FL,80); kk=k*p[2]
    s,c=surf(); c.save(); c.translate(p[0],p[1]-4); c.scale(1,.13); c.arc(0,0,210,0,7); c.restore(); c.set_source_rgba(.10,.01,.03,.6); c.fill(); im=over(im,s)
    L=cv2.warpAffine(q,np.float32([[kk,0,p[0]-xm*kk],[0,kk,p[1]-yb*kk]]),(W,H),flags=cv2.INTER_LINEAR); yy=np.clip((np.arange(H)-500)/1200,0,1)[:,None,None]; L[...,:3]*=(1.02-.20*yy)*np.float32((.86,.97,1.03)); im=im*(1-L[...,3:])+L[...,:3]
    gx=steps(np.exp(-(((np.mgrid[0:H,0:W][1]-540)/640)**2+((np.mgrid[0:H,0:W][0]-900)/900)**2)).astype(np.float32),((0,.25),(.38,.62),(.66,1.)))[...,None]*m+.88*(1-m); return np.clip(im*(.62+.45*gx),0,255)
def macro(a=0.,cl=0.,seed=0):
    """the lock fills the frame: the pick turns, the brass gives; a: turn 0..1, cl: the click's flash"""
    d=A.door().astype(np.float32); z=7.6; im=cv2.warpAffine(d,np.float32([[z,0,540-225*z],[0,z,900-1500*z]]),(W,H),flags=cv2.INTER_CUBIC)*.34; s,c=surf()
    c.save(); c.translate(540,900); c.scale(1,1)
    A.rr(c,-330,-560,660,1120,120); c.set_source_rgb(.86,.62,.22); c.fill_preserve(); c.save(); c.clip_preserve(); [(c.new_path(),c.move_to(x,-600),c.line_to(x+w_,-600),c.line_to(x+w_-420,600),c.line_to(x-420,600),c.close_path(),c.set_source_rgb(.97,.79,.38),c.fill()) for x,w_ in ((120,130),(300,40))]; c.restore(); A.rr(c,-330,-560,660,1120,120); c.set_source_rgb(*F.INK); c.set_line_width(22); c.stroke()
    A.rr(c,-282,-512,564,1024,90); c.set_source_rgb(.50,.32,.09); c.set_line_width(9); c.stroke()
    for x,y in ((0,-430),(0,430)):
        c.arc(x,y,44,0,7); c.set_source_rgb(.70,.48,.16); c.fill_preserve(); c.set_source_rgb(*F.INK); c.set_line_width(12); c.stroke(); c.save(); c.translate(x,y); c.rotate(.5); c.move_to(-28,0); c.line_to(28,0); c.stroke(); c.restore()
    c.arc(0,0,190,0,7); c.set_source_rgb(.74,.50,.16); c.fill_preserve(); c.set_source_rgb(*F.INK); c.set_line_width(16); c.stroke()
    c.rotate(a*math.pi/2); c.arc(0,-34,62,0,7); c.set_source_rgb(.05,.02,.03); c.fill(); c.move_to(-34,0); c.line_to(-58,132); c.line_to(58,132); c.line_to(34,0); c.fill()
    c.restore(); im=over(im,s); s,c=surf()                                       # the pick from the left, a hook at its end
    c.save(); c.translate(540,900); c.rotate(-.10+.24*a); c.set_line_cap(1); c.set_line_join(1)
    for lw,col in ((50,F.INK),(30,(.72,.76,.82)),(9,(.95,.97,1))): c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(-760,-30 if lw>9 else -38); c.line_to(-30,-20 if lw>9 else -28); c.line_to(8,24-60*a); c.stroke()
    c.restore(); im=over(im,s); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); im=im*steps(np.exp(-(((xx-600)/560)**2+((yy-820)/760)**2)),((0,.55),(.25,.82),(.55,1.08)))[...,None]; im=wob(im,seed)
    if cl>0: im=F.rays(im,540,900,230+190*cl); im=im+steps(np.exp(-(((xx-540)/260)**2+((yy-900)/260)**2)),((0,0.),(.25,.35),(.6,1.)))[...,None]*np.float32((40,95,130))*(1. if cl>.5 else .5 if cl>.2 else 0)
    return np.clip(im,0,255)
def board(o):
    c=cv2.VideoCapture("We_Closed_filmas_v6.mp4"); v={}
    for i in range(110):
        k,f=c.read()
        if i in (0,40,103): v[i]=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
    L=[("1  0,0  Rakina",v[0]),("2  0,5  Visraktis",macro(.35)),("3  0,8  Klik",macro(1,1)),("4  1,1  „Perfetto.“",v[40]),("5  1,7  Delnas ant durų",push(0)),("6  2,0  Durys pasiduoda",push(13,lean=3)),("7  2,3  Liūtas skyla",front(40,11)),
       ("8  2,6  Visas kazino",front(86,12)),("9  3,0  Triumfas",back(70,12,300)),("10  3,3  Atsimerkia",back(72,13,330)),("11  3,5  Dad žiūri į kortas",dad_close(1.72,True)),("12  3,8  Pakelia akis",dad_close(1.80)),("13  4,1  Šypsena dingsta",back(74,113,400)),("14  4,4  Rankos žemyn",back(75,14,420))]
    from PIL import Image,ImageDraw,ImageFont
    import glob; fp=[x for x in glob.glob("/usr/share/fonts/**/*.ttf",recursive=True) if "DejaVuSans-Bold" in x or "LiberationSans-Bold" in x][0]; ft=ImageFont.truetype(fp,24); cw,ch=420,747; B=Image.new("RGB",(7*(cw+16)+16,2*(ch+56)+16),(24,22,28)); d=ImageDraw.Draw(B)
    for i,(n,f) in enumerate(L):
        x,y=16+(i%7)*(cw+16),16+(i//7)*(ch+56); B.paste(Image.fromarray(cv2.cvtColor(cv2.resize(np.clip(f,0,255).astype(np.uint8),(cw,ch),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(x,y)); d.text((x+4,y+ch+8),n,font=ft,fill=(245,235,220))
    B.save(o)
if __name__=="__main__": board(sys.argv[1])
