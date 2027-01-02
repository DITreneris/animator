"""Not Mine (money heist 5) v2, the ground: Going Down's house after film 4, Tomas's pistol clips keyed, the shared lamp and bag.
Every picture is float32 BGR; cut-outs are premultiplied BGRA with alpha 0..1, as in the whole heist code."""
import sys,os; NMA=sys.argv[1:]; sys.argv=["x"]; ME5="/home/claude/ag/heist/serijos/s5/v2/"; CACHE="/tmp/a2/w/"; os.makedirs(CACHE,exist_ok=True)
[sys.path.insert(0,p) for p in ("/home/claude/ag/heist/serijos/s4","/home/claude/ag/heist/serijos/bendri",ME5)]
from gd_v4 import *; import gd_v4 as K4, math, subprocess, daiktai as DK
_st,_pt=K4._st,K4._pt; MUS=ME4+"mustard/"; UP0=b.up
def up2(q,k):
    """the heist's own enlarging (ep1/cover_v1.up); its sharpening leaves black ink beside purple and red a little green: back to black"""
    P=UP0(q,k); c=P[...,:3]; hi=np.maximum(c[...,0],c[...,2]); m=(hi<34)&(c[...,1]>hi)&(c[...,1]<75); c[...,1][m]=hi[m]; return P
for m_ in list(sys.modules.values()):                        # in this process only: no file of the others is touched
    if getattr(m_,"up",None) is UP0: m_.up=up2
# ---------- Mr. Mustard out of Tomas's clips: whole frames, the cream ground gone
def clip_frame(name,n):
    f=CACHE+"%s_%02d.png"%(name,n)
    if not os.path.exists(f): subprocess.run(["ffmpeg","-v","error","-y","-i",MUS+name+".mp4","-vf","select=eq(n\\,%d)"%(n-1),"-frames:v","1",f],check=True)
    return cv2.imread(f).astype(np.float32)
def key_cream(a,keep=None,low=6.,hole=90,bg=None):
    """the ink line closes every figure, so the ground is what the frame's edge can reach; soft edge pixels are un-mixed from the cream"""
    bg=np.median(a[:30].reshape(-1,3),0) if bg is None else bg; d=np.abs(a-bg).max(2); n,l,s,_=cv2.connectedComponentsWithStats((d<13).astype(np.uint8),connectivity=4); edge=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]); out=np.isin(l,[t for t in edge if t])
    for t in range(1,n):                                            # the ground seen through an arm or between the legs
        if s[t,4]>hole and t not in edge and np.abs(a[l==t].mean(0)-bg).max()<4.5: out|=(l==t)
    o=out.astype(np.uint8); near=cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0; top=cv2.dilate(d,np.ones((7,7),np.uint8)); al=np.where(near,np.clip((d-low)/np.maximum(top-low,40),0,1),1.); al[out]=0
    c=np.where(al[...,None]>.02,(a-(1-al[...,None])*bg)/np.maximum(al[...,None],.02),0).clip(0,255); p=np.dstack([c*al[...,None],al]).astype(np.float32)
    n,l,s,ce=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); big=[t for t in range(1,n) if s[t,4]>(keep or 1500)]; m=cv2.dilate(np.isin(l,big).astype(np.uint8),np.ones((5,5),np.uint8)); return p*m[...,None]
@b.once
def mm(name,n,keep=None):
    """a frame of the clip, cut to itself; keep: the smallest piece that stays (20000: him and his cap, without the clip's smoke)"""
    return key_cream(clip_frame(name,n),keep)
def feet(p):
    """the middle of his slippers and the ground under them"""
    a=p[...,3]>.5; Y=np.where(a.any(1))[0].max()+1; X=np.where(a[Y-60:Y].any(0))[0]; return (X.min()+X.max())/2,Y
# ---------- the house after film 4, without the car (the lamp's light lies between them); levels: act 1, lit .70, dark
DIMK=.70; SW=(0,3),(1,3),(2,3)
def pamw(im,n,x=84,k=.56,y=-16):
    """Pam of the sixteen poses behind her desk"""
    o=im.copy(); p=b.poz("pam_%02d"%n); im=_st(im.copy(),p,k,{1:95,2:95,16:115,8:75,14:61}[n],p.shape[0],CX[0]+x,b_(0)+y); im=b.front(im,0,0,b.rm(0,0,b.DESK)); o[win(im,0,0)]=im[win(im,0,0)]; return o
@b.once
def vale_sw():
    """Vale, a finger on the switch (valeD, row 4, first)"""
    a=cv2.imread("/home/claude/ag/heist/ep4/src/valeD.jpg").astype(np.float32); q=512; c=a[3*q+6:4*q-6,6:q-6]; return key_cream(c,low=10.,hole=700,bg=np.median(c[20:200,10:90].reshape(-1,3),0))
def mic(c,x,y,bx,by,rot):
    """his microphone on its arm, the same as in film 4, pushed down"""
    c.move_to(*bx); c.line_to(*by); c.line_to(x,y); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.save(); c.translate(x-3,y-3); c.rotate(rot); c.rectangle(-9,-18,18,32); fill(c,(.16,.16,.20),3)
    for q in (-12,-7,-2): c.move_to(-5.5,q); c.line_to(5.5,q); c.set_source_rgb(.42,.43,.52); c.set_line_width(1.8); c.stroke()
    c.restore()
MIC=lambda c: mic(c,CX[1]+138,b_(2)-37,(CX[1]+169,b_(2)-14),(CX[1]+162,b_(2)-34),-1.18)
def hus(lit,act=(),ppl=("otto:228","pat","boy","vale","cain:o","suzan","don","robot","pam:8"),top="shut",car=False,tv=True,dim=DIMK):
    """the whole house as film 4 left it: Vale's sill broken, the detective's side window smashed, his chair empty"""
    im=b.PL.copy(); im=b.shut(im) if top=="shut" else im
    for p in ppl:
        k,_,v=p.partition(":")
        if k=="otto": im=otto(im,int(v),84)
        elif k=="pam": im=pamw(im,int(v))
        elif k=="caino": o_=im.copy(); im=_st(im.copy(),clean("cain_12"),1.02,62,0,CX[0]+86,RY[1]+14); o_[win(im,0,1)]=im[win(im,0,1)]; im=o_
        elif k=="valesw": o_=im.copy(); im=_st(im.copy(),vale_sw(),.34,256,395,CX[1]+78,b_(2)-26); im=b.front(im,1,2,b.rm(1,2,b.VDESK)); im=_pt(im,MIC); o_[win(im,1,2)]=im[win(im,1,2)]; im=o_
        elif k=="suz4": o_=im.copy(); im=_st(im.copy(),clean("suzan_04"),.84,84,0,CX[2]+80,RY[1]+17); o_[win(im,2,1)]=im[win(im,2,1)]; im=o_
        elif k=="robot": im=M.robw(im,(False,0,(0,1,1),0))
        else: im=b.ppl(p,im.copy(),None)
    if tv and (2,3) in lit: im=b.ppl("tv",im.copy(),b.tv_pic(None))
    for i in range(3):
        for j in range(5):
            if i==2 and j==4: continue
            s=win(im,i,j,4)
            if (i,j) not in lit: a=im[s].mean(2,keepdims=True); im[s]=SHADE*.80+(a*.6+im[s]*.4)*.10
            elif (i,j) not in act: im[s]=im[s]*dim+SHADE*(1-dim)*.35
    im=M.cabin2(im,RY[0]); im=_pt(im,lambda c:[(c.arc(b.LM,RY[j]+WH/2,9,0,7),fill(c,(1,.83,.25) if j==0 else (.20,.24,.36),4)) for j in range(5)])
    if (2,4) not in lit: q=(slice((RY[4]-2)*Z,(b_(4)+28)*Z),slice((CX[2]-8)*Z,(CX[2]+WW+10)*Z)); a=im[q].mean(2,keepdims=True); im[q]=SHADE*.55+(a*.5+im[q]*.5)*.24
    if "lift" not in lit: q=(slice((RY[0]-22)*Z,(b_(0)+12)*Z),slice((b.LX+2)*Z,(b.LX+b.LW-2)*Z)); a=im[q].mean(2,keepdims=True); im[q]=SHADE*.55+(a*.5+im[q]*.5)*.24; im=_pt(im,lambda c:(c.arc(b.LM,RY[0]+WH/2,9,0,7),fill(c,(.20,.24,.36),4)))
    return smash(sills(im,"broken"))
def rim(p,lilac=False,w=7):
    """the outermost pixels of a keyed drawing still carry the colour of its ground (green; lilac where the key took too much green out): made neutral, and the half-clear ones dark, as the ink line they belong to"""
    a=p[...,3:]; c=p[...,:3]/np.maximum(a,.02); e=cv2.erode((p[...,3]>.97).astype(np.uint8),np.ones((w,w),np.uint8))==0; hi,lo=np.maximum(c[...,0],c[...,2]),np.minimum(c[...,0],c[...,2])
    c[...,1]=np.where(e,np.minimum(c[...,1],lo+.36*(hi-lo)+1),c[...,1]); d=lo-c[...,1]; m=e&(d>4)&lilac
    for i in (0,2): c[...,i]=np.where(m,np.maximum(c[...,i]-d,0),c[...,i])
    c=np.where(a<.97,c*.5,c); return np.dstack([c*a,a]).astype(np.float32)
@b.once
def clean(n): return rim(b.rgba(b.H_+"poz/%s.png"%n))        # a cell of the sixteen-pose sheets in its own colours
b.poz=clean                                                  # for the people behind the other windows too (in this process only)
HALL={(i,j) for i in range(3) for j in range(5)}|{"lift"}
def plate(name,f):
    """a state of the house, drawn once, kept on the disk"""
    p=CACHE+name+".npy"
    if not os.path.exists(p): np.save(p,f().clip(0,255).astype(np.uint8))
    return np.load(p,mmap_mode="r")
# ---------- a picture through the standing camera: everything after the house is drawn at the film's own size
class Shot:
    def __init__(s,im,x0,y0,W,sharp=True):
        s.x0,s.y0,s.k=x0,y0,C/W; s.tint=None; m=6; a=int(np.floor((x0-m)*Z)); c_=int(np.floor((y0-m)*Z)); w=int((W+2*m)*Z); h=int((W*16/9+2*m)*Z); xs=np.clip(np.arange(a,a+w),0,im.shape[1]-1); ys=np.clip(np.arange(c_,c_+h),0,im.shape[0]-1); q=np.asarray(im[ys[0]:ys[-1]+1])[ys-ys[0]][:,xs].astype(np.float32); r=s.k/Z
        if sharp and r>1.12: q=b.up(np.dstack([q,np.ones(q.shape[:2],np.float32)]),r)[...,:3]; r=1.
        s.q=cv2.warpAffine(q,np.float32([[r,0,-(x0*Z-a)*s.k/Z],[0,r,-(y0*Z-c_)*s.k/Z]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    def st(s,p,k,px,py,x,y,rot=0,flip=False):
        if s.tint is not None: p=p.copy(); p[...,:3]*=np.float32(s.tint)
        s.q=_st(s.q,p,k,px,py,x-s.x0,y-s.y0,rot,flip,z=s.k); return s
    def pt(s,f): s.q=_pt(s.q,lambda c:(c.translate(-s.x0,-s.y0),f(c)),s.k); return s
    def X(s,x,y): return (x-s.x0)*s.k,(y-s.y0)*s.k
    def out(s): return s.q.clip(0,255).astype(np.uint8)
# ---------- Filipe sitting, seen from the front
@b.once
def whole5(n,F=4,ink=78):
    """Filipe of fall sheet n (15 waves, 16 hands down), all of him, cut along his own ink lines: the closed fields of the cream car round him are found and left out, the shine of his shoes stays"""
    E=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); c=b.cell("krenta",n); h,w=c.shape[:2]; a=cv2.resize(c,(w*F,h*F),interpolation=cv2.INTER_CUBIC); al=a[...,3].clip(0,1); rgb=a[...,:3]/np.maximum(al[...,None],.05); V=rgb.max(2); blue=rgb[...,0]-rgb[...,2]
    poly=np.zeros((h*F,w*F),np.uint8); cv2.fillPoly(poly,[np.int32([(x*F,y*F) for x,y in b.LEG[n]])],1); poly=cv2.dilate(poly,E(3*F)); poly[296*F:330*F,232*F:374*F]=1; zone=np.zeros_like(poly); zone[300*F:]=1
    nn,l,s,_=cv2.connectedComponentsWithStats(((V>ink)&(al>.5)).astype(np.uint8),connectivity=4); inn=np.bincount(l[(poly==1)&(zone==1)],minlength=nn)/np.maximum(s[:,4],1); teal=np.bincount(l.ravel(),blue.ravel(),minlength=nn)/np.maximum(s[:,4],1); x0,y0,x1,y1=s[:,0]/F,s[:,1]/F,(s[:,0]+s[:,2])/F,(s[:,1]+s[:,3])/F
    body=(y0<300)&(s[:,4]>200); car=~body&((inn<.55)|(teal>5)); car[0]=False
    if n==16: car|=(y0>354)&(y1<378)&(((x0>=266)&(x1<=287))|((x0>=328)&(x1<=347)))                 # the roof seen between his hands and his knees
    Y=np.arange(h*F)[:,None]/F; out=cv2.dilate((car[l]|((blue>6)&(V>45)&(Y>352))).astype(np.uint8),np.ones((3,3),np.uint8)); up=cv2.dilate(body[l].astype(np.uint8),E(3*F))
    m=((al>.5)&(out==0)&((poly==1)|(up==1))).astype(np.uint8); m[zone==0]=al[zone==0]>.5; o=cv2.morphologyEx(m,cv2.MORPH_OPEN,E(2*F)); m=np.where(zone==1,o,m).astype(np.uint8)
    if n==15: m[446*F:459*F,372*F:384*F]=0                                                              # the end of a wiper
    k,q,t,_=cv2.connectedComponentsWithStats(m); m=(q==1+t[1:,4].argmax()).astype(np.uint8); k,q,t,_=cv2.connectedComponentsWithStats(1-m,connectivity=4)
    for i in range(1,k):
        if t[i,4]<400*F and t[i,1]>440*F: m[q==i]=1
    f=cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.8),(w,h),interpolation=cv2.INTER_AREA); f[:298]=1; A=np.minimum(c[...,3],f); return np.dstack([c[...,:3]/np.maximum(c[...,3:],.02)*A[...,None],A]).astype(np.float32)
# ---------- the street's own things
@b.once
def carp(n):
    """the car's two pieces (back, dent) with a soft edge: the cut of film 4 is in steps, which show this near"""
    p=b.don_car("back") if n=="back" else b.dent_car(); B=cv2.GaussianBlur(p,(0,0),1.); a=np.clip((B[...,3:]-.5)*1.25+.5,0,1); e=np.abs(B[...,3:]-p[...,3:])>.01; c=np.where(e,B[...,:3]/np.maximum(B[...,3:],.05),p[...,:3]/np.maximum(p[...,3:],.05)); return np.dstack([c*a,a]).astype(np.float32)
@b.once
def gg(n): return rim(g(n),True)                                  # a cell of film 4's sheets
def carin(s):
    """Don's car with film 4's dent"""
    s.pt(lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for n in ("back","dent"): s.st(carp(n),.40,958,1010,X0,Y0)
    return s
def lampz(k,lit,hole=128,ln=2.5,warm=(.40,.335,.31),post=(.135,.155,.225),postl=(.24,.28,.385)):
    """the shared lamp; hole: how high over its foot the bullet went into the post. It stands nearer to us than the people, so its ink is thinner and its side quieter: they are to be seen first"""
    import inspect
    src=inspect.getsource(DK.lamp).replace("(-.5,-128)","(-.5,-HOLE_)").replace("def lamp(","def lamp_(").replace("(1.,.80,.33)","(.94,.72,.34)").replace("(1.,.95,.70)","(.98,.88,.62)")
    ns=dict(DK.__dict__); ns["HOLE_"]=hole; ns["LN"],ns["WARM"],ns["POST"],ns["POSTL"]=ln,warm,post,postl; exec(src,ns); return ns["lamp_"](k,lit,"post")
def lampin(s,x,y,k,lit,hole=128):
    z=k*s.k; P=lampz(z,lit,hole)[:,::-1].copy(); return s.st(P,1/s.k,P.shape[1]-DK.LFX*z,DK.LFY*z,x,y)
def man(s,name,n,x,y,h,keep=None,shade=True):
    """Mr. Mustard: a whole frame of Tomas's clip, his slippers' middle on x,y"""
    p=mm(name,n,keep); fx,fy=feet(p)
    if shade: s.pt(lambda c:(c.save(),c.translate(x+2,y-3),c.scale(h*.33,h*.035),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill()))
    return s.st(p,h/955.,fx,fy,x,y)
def bagz(s,state,x,y,k=.080,rot=0,peel=.52):
    """the shared bag, its foot on x,y"""
    z=min(k*s.k*1.0,3.); P=DK.bag(z,state,peel); return s.st(P,k/z*1.0,600*z,812*z,x,y,rot)
def dusk(q,m=(.66,.60,.58)): return q*np.float32(m)
# ---------- a window close: the painted room itself (997 px), not the small plate
import namas5x5_v3 as NE
LIBS="/home/claude/ag/heist/namas/B/src/"; CG=LIBS+"the-blueprint__rough_work__pic_hands__cain_gemini__debate_v1__"
def roomz(s,i,j):
    """the room of window i,j drawn large, its place as in the plate"""
    n,x,y,q=NE.ROOMS[(i,j)]; a=cv2.imread(NE.G+n+".png").astype(np.float32); k=WW/q*s.k; X,Y=s.X(CX[i],RY[j]); w=cv2.warpAffine(a,np.float32([[k,0,X-x*k],[0,k,Y-y*k]]),(1080,1920),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return w
def glassmask(s,i,j,d=5.2):
    x0,y0=s.X(CX[i]+d,RY[j]+d); x1,y1=s.X(CX[i]+WW-d,RY[j]+WH-d); r=2.2*s.k; return M._paint(np.zeros((1920,1080,3),np.float32),lambda c:(c.new_path(),c.arc(x1-r,y0+r,r,-np.pi/2,0),c.arc(x1-r,y1-r,r,0,np.pi/2),c.arc(x0+r,y1-r,r,np.pi/2,np.pi),c.arc(x0+r,y0+r,r,np.pi,1.5*np.pi),c.close_path(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255
def inroom(s,i,j,fn,tone=None,over=None):
    """fn draws on a Shot whose picture is the room; only its window shows it. tone: what the light does to all of it; over: drawn after the tone"""
    m=glassmask(s,i,j); keep=s.q; s.q=roomz(s,i,j); fn(s)
    if tone: s.q=tone(s.q)
    if over: over(s)
    s.q=keep*(1-m)+s.q*m; d=4.4
    return s.pt(lambda c:(c.rectangle(CX[i]+d,RY[j]+d,WW-2*d,WH-2*d),c.set_source_rgb(.060,.045,.085),c.set_line_width(3.6),c.stroke()))
def frontz(s,i,j,poly):
    """a piece of the room (its own 997 px points) in front of whoever stands behind it"""
    r=roomz(s,i,j); P=[s.X(*NE.at(i,j,*p)) for p in poly]; m=M._paint(np.zeros((1920,1080,3),np.float32),lambda c:(c.new_path(),[c.line_to(*p) for p in P],c.close_path(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255; s.q=s.q*(1-m)+r*m; return s
