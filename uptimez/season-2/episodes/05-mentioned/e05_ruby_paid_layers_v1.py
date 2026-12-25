"""The layers of e05_ruby_paid_v1.py, as they were made on 24-25 Dec (three steps, each its own process: the hero studio, the bundle, the mouths; work dir /tmp/rw/n)."""
RB = r'''
import sys,os; S2="/home/claude/animator/uptimez/season-2"; sys.path[:0]=[S2+"/ruby-tv"]
import ruby_tv_hero_lib as L, cv2, numpy as np, cairo
W,H=1080,1920; DX,DY=-120,300
spec=[s for s in L.Hs.R_POSES if s[0]=="R04"][0]
fx,fy,z=L.Hs.SHOTS["medium"]; print(L.Hs.SHOTS)
bg=L._render(spec,ruby=False,shot=(fx-DX/2/z,fy-DY/2/z,z)); lib=cv2.imread(L.LIB+"ruby_R04.png")
M=np.float32([[1,0,DX],[0,1,DY]]); a=np.zeros((H,W),np.float32); a[14:,14:-14]=1; a=cv2.GaussianBlur(a,(0,0),5)
im=(bg*(1-cv2.warpAffine(a,M,(W,H))[...,None])+cv2.warpAffine(lib,M,(W,H))*cv2.warpAffine(a,M,(W,H))[...,None]).astype(np.uint8)
cv2.imwrite("/tmp/rw/n/r0.png",im); cv2.imwrite("/tmp/rw/n/r0s.png",cv2.resize(im,(540,960)))
cv2.imwrite("/tmp/rw/n/hand.png",cv2.resize(im[900:1300,560:1080],None,fx=1.6,fy=1.6))
a=np.zeros((H,W),np.float32); a[8:,8:-3]=1; a=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),1.5),M,(W,H))[...,None]
im=(bg*(1-a)+cv2.warpAffine(lib,M,(W,H))*a).astype(np.uint8)
T=cv2.warpAffine(lib,M,(W,H)); g=cv2.cvtColor(T,cv2.COLOR_BGR2GRAY); r=(g>105).astype(np.uint8); r=r[1005:1225,690:960].copy(); r[:, -14:]=1
fl=cv2.connectedComponents(r,connectivity=4)[1]; out=fl==fl[2,150]
for p in ((200,200),(2,2)): out|=(fl==fl[p])&(fl[p]>0)
hm=np.zeros((H,W),np.uint8); hm[1005:1225,690:960]=(~out); n_,lb,st,_=cv2.connectedComponentsWithStats(hm); hm=(lb==1+np.argmax(st[1:,4])).astype(np.uint8); hm[:, :696]=0
HAND=cv2.GaussianBlur(hm.astype(np.float32),(0,0),.8)[...,None]
fe=np.clip((950-np.arange(W))/170.,0,1).astype(np.float32); fe=np.tile(fe,(H,1)); fe[:, :700]=1; tp=np.clip((np.arange(H)-308)/30.,0,1).astype(np.float32)[:,None]
near=cv2.GaussianBlur(cv2.dilate(hm,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1)
k=np.maximum(fe*fe*(3-2*fe),near)*tp; k[1505:1775,900:]=0; k=np.minimum(k,a[...,0])[...,None]; im=(bg*(1-k)+T*k).astype(np.uint8)
def money(im,s=6.2,x=834,y=1052,ang=.03):
    b=cv2.imread("/tmp/rw/n/bundle.png",-1).astype(np.float32); b[...,:3]*=b[...,3:]/255; o=L.over(im,b.astype(np.uint8))
    m=HAND
    return (o*(1-m)+im*m).astype(np.uint8)
def show(im,cap):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*L.RED); c.rectangle(0,0,W,301); c.fill(); c.set_source_rgb(*L.GOLD); c.rectangle(0,301,W,7); c.fill()
    L.sunrise(c,86,271,34); L.font(c,92,"Lilita One",0); c.set_source_rgb(1,1,1); c.move_to(156,275); c.show_text("PAID MENTION")
    c.set_source_rgb(.95,.2,.2); c.rectangle(W-196,205,136,66); c.fill(); L.font(c,44); c.set_source_rgb(1,1,1); e=c.text_extents("LIVE"); c.move_to(W-128-e.width/2-e.x_bearing,254); c.show_text("LIVE")
    if cap:
        L.font(c,60); e=c.text_extents(cap); c.set_source_rgba(*L.CREAM,1); c.rectangle(60,1325,e.width+76,104); c.fill(); c.set_source_rgb(*L.GOLD); c.rectangle(60,1325,16,104); c.fill(); c.set_source_rgb(*L.INK); c.move_to(100-e.x_bearing,1398); c.show_text(cap)
    return L.over(im,L.bgra(s))
im=money(im); A1,A2=show(im,"Don."),show(im,"And now, the weather."); cv2.imwrite("/tmp/rw/n/A1.png",A1); cv2.imwrite("/tmp/rw/n/A2.png",A2)
cv2.imwrite("/tmp/rw/n/A.png",np.hstack([cv2.resize(A1,(720,1280),interpolation=cv2.INTER_AREA),cv2.resize(im[715:1355,560:1080],(1040,1280))]))
cv2.imwrite("/home/claude/E02-gagai/Ruby_darbinis_kadras.png",im)
'''
BD = r'''
import sys; S2="/home/claude/animator/uptimez/season-2"; sys.path[:0]=[S2+"/props"]; sys.argv=["x","/tmp/rw/n/bag"]
import bag_sheet_v3 as B, cairo
from kit import Ctx
_m=B.club_mark; B.club_mark=lambda k,x,y,s=1.0,micro=False: _m(k,x,y,s*1.02,False)
s=6.2; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(sf); B.bundle(Ctx(c,0),816,1105+4*s,s,.0); sf.write_to_png("/tmp/rw/n/bundle.png")
'''
MO = r'''
exec(open("/tmp/rw/n/rb.py").read().split("cv2.imwrite(\"/tmp/rw/n/r0.png\"")[0]); Hs=L.Hs
import inspect; _q=inspect.getsource(Hs._smile_open).split("    c.set_source_rgba(1, 1, 1, 0.8)")[0]; exec(compile(_q,"smile","exec"),Hs.__dict__)          # no gloss stroke: at these heights it hangs under the lip as a white dash
EMPTY=cv2.imread("/home/claude/animator/uptimez/season-2/episodes/05-mentioned/src_img/ruby_paid/empty.png"); shot=(fx-DX/2/z,fy-DY/2/z,z); sp=list(spec); sp2=list(spec); sp2[8]=[]
def R(v,s=spec,lid=None):
    Hs.TALK[0]=None if v=="X" else v; Hs.BLINK[0]=lid
    try: return L._render(tuple(s),shot=shot)
    finally: Hs.TALK[0]=None; Hs.BLINK[0]=None
X=R("X"); X2=R("X",sp2); P={v:R(v,sp2) for v in Hs.VISEMES if v!="X"}
area=np.zeros((H,W),np.uint8)
for v in P: area|=(cv2.absdiff(P[v],X2).max(2)>8).astype(np.uint8)
bx=np.zeros((H,W),np.uint8); bx[798:930,212:474]=1; area|=(cv2.absdiff(EMPTY,X2).max(2)>30).astype(np.uint8)&bx; area=cv2.dilate(area,np.ones((9,9),np.uint8)); ys,xs=np.nonzero(area); print("mouth",xs.min(),xs.max(),ys.min(),ys.max())
hsv=cv2.cvtColor(EMPTY,cv2.COLOR_BGR2HSV); mic=((hsv[...,1]<70)&(hsv[...,2]<215)).astype(np.uint8); mic[:915]=0; mic=cv2.dilate(cv2.morphologyEx(mic,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),np.ones((5,5),np.uint8)); area=area&(1-mic)
A=cv2.GaussianBlur(area.astype(np.float32),(0,0),1.2)
for v in P: cv2.imwrite("mouth_%s.png"%v,np.dstack([P[v],(A*255).astype(np.uint8)]))
for nm,l in (("half",1.0),("shut",7.0)):
    e=R("X",spec,l); a=cv2.dilate((cv2.absdiff(e,X).max(2)>8).astype(np.uint8),np.ones((9,9),np.uint8)); cv2.imwrite("lid_%s.png"%nm,np.dstack([e,(cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2)*255).astype(np.uint8)]))
def lay(n):
    q=cv2.imread(n,-1); k=q[...,3:]/255.; return (EMPTY*(1-k)+q[...,:3]*k).astype(np.uint8)
cv2.imwrite("ms.png",np.hstack([cv2.resize(m[500:1020,60:700],(320,260)) for m in [EMPTY]+[lay("mouth_%s.png"%v) for v in ("M","A","E","O","F")]+[lay("lid_half.png"),lay("lid_shut.png")]]))

exec("def show("+open("/tmp/rw/n/rb.py").read().split("def show(")[1].split("im=money(im)")[0].replace("return L.over(im,L.bgra(s))","return s"))
for n,c in (("band",None),("cap_don","Don."),("cap_weather","And now, the weather.")): show(None,c).write_to_png(n+".png")
'''
