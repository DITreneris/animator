"""One Sip (money heist 4): cut-outs and helpers"""
import sys,os,math; sys.path.insert(0,"/home/claude/ag/heist/ep1"); _a=sys.argv; sys.argv=["x"]
import cv2,numpy as np,cairo
from sheets import cell
from cover_v1 import up,box
sys.argv=_a; W,H=1080,1920; HERE=os.path.dirname(os.path.abspath(__file__))+"/"; S=HERE+"src/"; INK=(.09,.05,.06)
def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); return s,c
def draw(im,fn):
    s,c=surf(); fn(c); s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); return im*(1-a[...,3:]/255)+a[...,:3]
def put(im,p,k,x,y,rot=0,ax=.5,ay=1.):
    """p (premultiplied, alpha 0..1): its point (ax,ay) of its own box lands on x,y"""
    x0,y0,x1,y1=box(p); cx=x0+(x1-x0)*ax; cy=y0+(y1-y0)*ay; M=cv2.getRotationMatrix2D((cx,cy),rot,k); M[0,2]+=x-cx; M[1,2]+=y-cy; w=cv2.warpAffine(p,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR); return im*(1-w[...,3:])+w[...,:3]
def prem(bgr,a): a=a.astype(np.float32); return np.dstack([bgr.astype(np.float32)*a[...,None],a])
def fill(c,col,lw=0): c.set_source_rgb(*col); (c.fill_preserve() if lw else c.fill()); (c.set_source_rgb(*INK),c.set_line_width(lw),c.stroke()) if lw else None
def outer(i,seeds=(),thr=92,drop=()):
    """the figure inside its ink line: what the border can reach without crossing ink is not her"""
    n,l=cv2.connectedComponents((i.max(2)>thr).astype(np.uint8),connectivity=4); o=np.zeros(n,bool); o[np.unique(np.r_[l[0],l[:,0],l[:,-1]])]=True
    for x,y in seeds: o[l[y,x]]=True
    o[0]=False; return (~o[l]).astype(np.uint8)
_={}
def once(f): return lambda *a: _.setdefault((f.__name__,)+a,None) if _.get((f.__name__,)+a) is not None else _.__setitem__((f.__name__,)+a,f(*a)) or _[(f.__name__,)+a]
def flat_cut(a,hole=260,thr=26,low=None):
    bg=np.median(a[:14].reshape(-1,3),0); d=np.abs(a.astype(int)-bg).max(2); k,l=cv2.connectedComponents((d<thr).astype(np.uint8),connectivity=4); e=np.unique(np.r_[l[0],l[:,0],l[:,-1]]); big=[t for t in range(1,k) if (l==t).sum()>hole or (low and (l==t).sum()>10 and low<np.where(l==t)[0].mean()<142)]
    return prem(a,cv2.GaussianBlur(cv2.erode((~np.isin(l,[t for t in e if t]+big)).astype(np.uint8),np.ones((2,2),np.uint8)).astype(np.float32),(0,0),.7))
def _pc(sheet,n): im=cv2.imread(S+"pam_library_%s.png"%sheet); q=im.shape[0]/4; j,i=(n-1)%4,(n-1)//4; return im[int(i*q)+5:int(i*q)+308,int(j*q)+5:int(j*q)+308].copy()
def _poly(P): m=np.zeros((303,303),np.uint8); cv2.fillPoly(m,[np.int32(P)],1); return m>0
RS={5:((760,700),(283,654),(460,1750)),16:((460,1750),)}
MUG=(66,172,222)
@once
def pam(what):
    """Pam, no season 1 badge: desk (both hands on a desk or a sill) | mug | cut (scissors) | down (points down)"""
    c=_pc("D_basic",16); m=c[:,::-1]; M=np.float32([[1,0,1],[0,1,0]]); m=cv2.warpAffine(m,M,(303,303)); z=_poly([(154,133),(198,133),(203,170),(206,238),(154,238)]); body=c.copy(); body[z]=m[z]
    a=body
    if what in ("mug","cut"):
        q={"mug":_pc("D_basic",14),"cut":_pc("E_office",5)}[what]; a=body.copy(); x=150; a[:274,:x]=q[:274,:x]; a[274:,:x]=np.median(body[280:300,4:20].reshape(-1,3),0)
        a[272:277,:x]=body[274:279,2:3]
        if what=="mug":
            z=_poly([(144,159),(146,158),(190,158),(191,212),(146,213)]); w=z&(q.min(2)>150); q[w]=(q[w].astype(float)*np.array(MUG)/250).clip(0,255); z2=_poly([(144,164),(150,160),(187,160),(190,164),(189,206),(184,210),(152,210),(146,206)]); a[z2]=q[z2]
        else: z=_poly([(146,226),(150,216),(194,195),(207,194),(204,203),(160,229),(150,234)]); z&=~((q.min(2)>225)); a[z]=q[z]; cv2.polylines(a,[np.int32([(158,214),(194,196),(207,194),(202,204),(162,228)])],False,(30,18,24),2,cv2.LINE_AA)
    gr=a.astype(int); gr=(gr[...,1]>gr[...,2]+22)&(gr[...,1]>gr[...,0]+6)&(np.mgrid[:303,:303][0]>130)&(np.mgrid[:303,:303][1]>150)&(np.mgrid[:303,:303][1]<206); a[cv2.dilate(gr.astype(np.uint8),np.ones((3,3),np.uint8))>0]=np.median(body[150:230,112:135].reshape(-1,3),0); return flat_cut(a,low=102)
@once
def vale():
    """Vale at the desk, hands on it: his podcast"""
    im=cv2.imread(S+"valeE.jpg"); q=512; return flat_cut(im[3*q+8:4*q-60,8:q-8],800,20)
def _red(a,w): r=a/np.float32((200,224,234))*np.float32((44,36,208)); return a*(1-w[...,None])+r*w[...,None]
@once
def car():
    """the red car, its nose to us, whole: the roof of drawing 6 over the nose of drawing 10"""
    u,d=cell("krenta",6),cell("krenta",10); o=d.copy(); o[:400]=0; M=np.float32([[1,0,6],[0,1,-127]]); t=cv2.warpAffine(u,M,(u.shape[1],u.shape[0])); t[:235]=0; cut=378; o=np.where((np.arange(len(o))<cut)[:,None,None],t,d).copy(); o[374:391,140:470]=np.float32((199,225,234,1)); cv2.line(o,(140,392),(470,392),(22,18,24,1),4,cv2.LINE_AA); a=o[...,:3]; w=np.clip(((a[...,2]-a[...,0])/np.maximum(a[...,2],30)-.07)/.05,0,1); w[a.max(2)<40]=0; Y,X=np.mgrid[:len(a),:a.shape[1]]; w[(Y>395)&(Y<428)&(((X>105)&(X<196))|((X>418)&(X<508)))&(a.min(2)>90)]=0; return np.dstack([_red(a,cv2.GaussianBlur(w.astype(np.float32),(0,0),.6)),o[...,3]]).astype(np.float32)
@once
def crash(n):
    """Filipe on the car (fall sheet n), the cream car made our red one, his suit left alone"""
    p=cell("krenta",n); a=p[...,:3]; light=cv2.erode(((a.min(2)>130)&(p[...,3]>.9)).astype(np.uint8),np.ones((3,3),np.uint8)); k,l,s,ce=cv2.connectedComponentsWithStats(light,connectivity=4); K=[]
    for t in range(1,k):
        if s[t,4]<25: continue
        m=np.median(a[l==t],0)
        if ce[t][1]>{8:330,9:335}.get(n,322) and m[2]<239.5 and m[2]-m[0]>24 and not(s[t,4]<400 and m[2]>236): K.append(t)
    K=[t for t in K if not(n in(10,11) and 385<ce[t][1]<432 and s[t,4]<900)]; w=cv2.GaussianBlur(cv2.dilate(np.isin(l,K).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.8); return np.dstack([_red(a,w),p[...,3]]).astype(np.float32)
@once
def hand(n):
    """Filipe's first person hands (sheet of 8), n 1..8"""
    im=cv2.imread("/home/claude/ag/heist/filipe/filipe_rankos_8.png",-1); q=384; j,i=(n-1)%4,(n-1)//4; a=im[i*512:(i+1)*512,j*q:(j+1)*q].astype(np.float32); return prem(a[...,:3],a[...,3]/255)
@once
def ruby(n,*s):
    i=cv2.imread(S+"ruby_R%02d.png"%n); m=outer(i,s or RS.get(n,())); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); k,l,st,_c=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); return prem(i,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.))
@once
def bag(): a=cv2.imread(S+"bag_yes.png",-1).astype(np.float32); al=a[...,3]/255; al[al<.6]=0; return prem(a[...,:3],al)
@once
def must(n):
    """Mr. Mustard: 1 front, 2 three-quarter, 3 side, 4 back; 5..8 busts"""
    im=cv2.imread(S+"sheet_32c_picked.jpg"); xs=[(330,740),(860,1250),(1380,1690),(1830,2250)][(n-1)%4]; a=im[40:1000,xs[0]:xs[1]] if n<5 else im[1020:1410,xs[0]:xs[1]]; bg=np.median(a[:8].reshape(-1,3),0); d=np.abs(a.astype(int)-bg).max(2); near=(d<22).astype(np.uint8); k,l=cv2.connectedComponents(near,connectivity=4); e=np.unique(np.r_[l[0],l[:,0],l[:,-1]]); big=[t for t in range(1,k) if (l==t).sum()>1500]; out=np.isin(l,[t for t in e if t]+big); return prem(a,cv2.GaussianBlur(cv2.erode((~out).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9))
CAMP=[(0,596),(0,420),(22,372),(40,300),(70,255),(120,225),(190,222),(250,238),(285,252),(300,236),(345,222),(365,178),(376,170),(374,60),(392,46),(735,46),(750,60),(747,170),(735,180),(752,222),(783,232),(788,254),(880,256),(894,270),(890,470),(878,482),(790,478),(780,508),(762,516),(778,560),(780,760),(742,862),(706,930),(655,1016),(0,1016)]
@once
def camman():
    """the cameraman from behind with his LIVE camera; the picture on his screen is ours"""
    a=cv2.imread(S+"A_wide_cameraman.jpg")[1560:2576,0:1000]; h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(CAMP)],1)
    b=a.astype(int); blue=(b[...,0]-b[...,2]>28)&(b[...,0]>95)&(b[...,0]<165); pink=(b[...,2]-b[...,0]>12)&(b[...,2]>120)&(b[...,2]<185)&(np.abs(b[...,1]-b[...,0])<22); glow=np.zeros_like(blue); glow[:225,255:870]=((b[:225,255:870,0]-b[:225,255:870,1]>6)&(b[:225,255:870].max(2)<190)&(b[:225,255:870].max(2)>72)); glow[40:186,370:752]=False
    bad=((blue|pink|glow)).astype(np.uint8); bad[262:482,340:632]=0; bad=cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); k,l,st,_c=cv2.connectedComponentsWithStats(bad); keep=np.isin(l,[t for t in range(1,k) if st[t,4]>500]); m[cv2.dilate(keep.astype(np.uint8),np.ones((3,3),np.uint8))>0]=0
    k,l,st,_c=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); return prem(a,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.))
def rope(c,P,w=14,col=(.83,.64,.34)):
    """a twisted rope along points P"""
    for lw,cc in ((w+8,INK),(w,col)): c.set_source_rgb(*cc); c.set_line_width(lw); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
    c.set_line_width(max(2,w*.16)); c.set_source_rgb(.50,.33,.14); L=0
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        d=math.hypot(x1-x0,y1-y0); n=(x1-x0)/max(d,1e-6),(y1-y0)/max(d,1e-6); t=(w*1.1-L%(w*1.1)) if d else 0
        while t<d: x,y=x0+n[0]*t,y0+n[1]*t; c.move_to(x-n[1]*w*.42-n[0]*w*.35,y+n[0]*w*.42-n[1]*w*.35); c.line_to(x+n[1]*w*.42+n[0]*w*.35,y-n[0]*w*.42+n[1]*w*.35); c.stroke(); t+=w*1.1
        L+=d
# ---- Don's own car: the open red one of his clip don_drive_side, he himself taken out
NAVY=(.11,.19,.33)
@once
def don_car(part):
    """front: body, windscreen, wheel (goes over whoever sits in it) | back: the seats | 1920x1080, door's top edge about y 645"""
    if part=="back":
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080); c=cairo.Context(s); c.set_line_join(1)
        for x in (860,1130): c.move_to(x,700); c.curve_to(x+10,600,x+40,520,x+62,478); c.curve_to(x+80,450,x+150,452,x+158,486); c.curve_to(x+168,560,x+164,640,x+160,700); c.close_path(); fill(c,NAVY,11); c.move_to(x+70,548); c.line_to(x+156,548); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        s.flush(); a=np.ndarray((1080,1920,4),np.uint8,s.get_data()).astype(np.float32); return np.dstack([a[...,:3],a[...,3]/255])
    a=cv2.imread(S+"dds_first.png").astype(np.float32); e=a[...,1]-np.maximum(a[...,0],a[...,2]); al=1-np.clip((e-20)/90,0,1); a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+3); X,Y=np.meshgrid(np.arange(1920),np.arange(1080)); line=np.interp(X,DOOR[0],DOOR[1]); al[(Y<line)&(X>782)]=0; n,l,st,_c=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); al*=cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((3,3),np.uint8)); p=prem(a,al)
    q=np.int32([(x,y) for x,y in zip(*DOOR) if 782<=x<=1330]); f=p.copy(); cv2.polylines(f,[q],False,(24,16,24,1.),9,cv2.LINE_AA); return f
DOOR=((0,782,900,1100,1250,1318,1920),(652,654,652,649,643,637,0))
@once
def sitter(n,cut):
    """Filipe of fall sheet n, from the belt up: cream car gone"""
    p=cell("krenta",n).copy(); p[cut:]=0; return p
def auto(im,k,x,y,n=None,cut=0,fk=1.,fx=1010,rot=0,dy=0):
    """Don's car, the middle of its wheels' line on x,y; n: who sits in it"""
    P=(958,1010); im=draw(im,lambda c:(c.save(),c.translate(x,y-4*k),c.scale(800*k,42*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill())); im=at_(im,don_car("back"),k,P,x,y,rot)
    if n: q=sitter(n,cut); x0,y0,x1,y1=box(q); im=at_(im,q,fk,((x0+x1)/2,cut),x+(fx-P[0])*k,y+(668-P[1])*k+dy,rot)
    return at_(im,don_car("front"),k,P,x,y,rot)
def at_(im,p,k,a,x,y,rot=0):
    q,f,z=(p,1.,k) if k<1.25 else (up(p,k),k,1.); M=cv2.getRotationMatrix2D((a[0]*f,a[1]*f),rot,z); M[0,2]+=x-a[0]*f; M[1,2]+=y-a[1]*f; w=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR); return im*(1-w[...,3:])+w[...,:3]

@once
def dent_car():
    """the same car after the hit: the bonnet of Tomas's E10 picture (e10_auto_ilenktas.png), so both films have one dent"""
    a=cv2.resize(cv2.imread(S+"e10_auto_ilenktas.png"),(1920,1080),interpolation=cv2.INTER_AREA).astype(np.float32); e=a[...,1]-np.maximum(a[...,0],a[...,2]); al=1-np.clip((e-20)/90,0,1); a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+3); d=prem(a,al); f=don_car("front").copy(); w=np.clip((628-np.arange(1920))/6.,0,1)[None,:,None]; return (d*w+f*(1-w)).astype(np.float32)
LEG={15:[(210,318),(184,334),(176,343),(186,350),(205,353),(221,347),(228,388),(236,438),(242,447),(234,466),(217,483),(218,492),(235,497),(262,490),(274,474),(280,458),(275,446),(273,436),(269,385),(268,366),(300,350),(320,350),(344,362),(348,385),(341,436),(337,452),(335,466),(343,476),(349,488),(370,497),(392,497),(397,485),(387,470),(371,452),(380,440),(390,400),(397,352),(390,335),(376,318)],
 16:[(232,318),(226,336),(223,350),(230,395),(238,440),(247,447),(236,466),(220,485),(222,493),(240,498),(262,490),(275,474),(281,458),(277,442),(270,400),(270,364),(280,352),(283,376),(290,386),(308,388),(330,383),(334,360),(341,364),(341,400),(336,440),(333,462),(343,478),(350,489),(374,498),(392,495),(394,484),(382,470),(364,448),(372,440),(382,400),(391,350),(387,330),(374,318)]}
@once
def whole_man(n):
    """Filipe of fall sheet n, all of him, no car (15 waves, 16 hands down, 7 just before the hit)"""
    p=cell("krenta",n).copy(); m=np.zeros(p.shape[:2],np.float32)
    if n==7: m[:372]=1
    else: m[:322]=1; g=np.zeros_like(m); cv2.fillPoly(g,[np.int32([(x*8,y*8) for x,y in LEG[n]])],1.,cv2.LINE_AA,3); g=cv2.erode(g,np.ones((5,5),np.uint8)); m=np.maximum(m,g); low=p[:440].max() and (p[...,:3].min(2)>120)&(np.mgrid[:len(p),:p.shape[1]][0]>446); m[cv2.dilate(low.astype(np.uint8),np.ones((3,3),np.uint8))>0]=0
    if n!=7:
        z=p[300:330]; car_=(z[...,2]-z[...,0]>24)&(z[...,2]<240); Y,X=np.mgrid[300:330,:p.shape[1]]; side=(X<178)|(X>402)|((Y>320)&((X<215)|(X>392))); m[300:330][side]=0
    return (p*cv2.GaussianBlur(m,(0,0),.8)[...,None]).astype(np.float32)
@once
def vale_wave():
    im=cv2.imread(S+"valeD.jpg"); q=im.shape[0]//4; return flat_cut(im[2*q+6:3*q-6,q+6:2*q-6],800,20)
DENT=(428,748)
def hit_car(im,k,x,y,n=None,fk=1.,rot=0,dx=0,dy=0):
    """the dented car with its DENT at x; the wheels stand on y; Filipe n sits in the dent"""
    P=(DENT[0],1010); im=draw(im,lambda c:(c.save(),c.translate(x+(958-P[0])*k,y-4*k),c.scale(800*k,42*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill())); im=at_(im,don_car("back"),k,P,x,y,rot); im=at_(im,dent_car(),k,P,x,y,rot)
    if n: im=at_(im,whole_man(n),fk,(290,318) if n==7 else (308,338),x+dx,y+(DENT[1]-1010)*k+dy,0)
    return im
