"""Heist 1 "We're Closed": review stills, 1080x1920. python3 we_closed_stills_v1.py  (assets in /dev/shm/k)"""
import sys, os, re, math
OUT=os.path.dirname(os.path.abspath(__file__))+"/"; R=os.path.abspath(OUT+"../../../../.."); K="/dev/shm/k/"
sys.path[:0]=[R+"/src"]
import cairo, cv2, numpy as np
from kit import Ctx, INK
from dh_cast import GOLD
import speech
W,H=1080,1920
g=dict(math=math,GOLD=GOLD,INK=INK); exec(re.search(r"def lion_mark.*?(?=\ndef lion_micro)",open(K+"bag.py").read(),re.S).group(0),g); lion=g["lion_mark"]
def surf():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def arr(s):
    s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32).copy(); return a      # premultiplied
def over(im,s):
    a=arr(s); return a[...,:3]+im*(1-a[...,3:]/255)
def paste(im,rgba,x,y):
    """straight-alpha layer at x,y"""
    h,w=rgba.shape[:2]; X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+w),min(H,y+h)
    p=rgba[Y0-y:Y1-y,X0-x:X1-x].astype(np.float32); a=p[...,3:]/255; im=im.copy(); im[Y0:Y1,X0:X1]=im[Y0:Y1,X0:X1]*(1-a)+p[...,:3]*a; return im
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fs(c,f,lw=9): c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()

def door():
    s,c=surf(); c.set_source_rgb(.36,.045,.085); c.paint()
    for x in (0,180,360,720,900): c.set_source_rgb(.20,.02,.05); c.set_line_width(7); c.move_to(x,0); c.line_to(x,H); c.stroke()
    for x in (90,270,810,990):
        for y in range(120,H,230):
            c.set_source_rgb(.20,.02,.05); c.arc(x,y,13,0,7); c.fill(); c.set_source_rgb(.55,.38,.14); c.arc(x-1,y-2,9,0,7); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(14); c.move_to(540,0); c.line_to(540,H); c.stroke()
    for x in (400,640):
        rr(c,x,850,40,300,20); fs(c,GOLD); c.set_source_rgb(1,.88,.5); c.set_line_width(7); c.move_to(x+13,880); c.line_to(x+13,1115); c.stroke()
    c.arc(540,560,235,0,7); fs(c,(.13,.05,.06),11); c.arc(540,560,212,0,7); c.set_source_rgb(*GOLD); c.set_line_width(12); c.stroke()
    c.save(); c.translate(540,560); c.scale(7.4,7.4); lion(c); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(8); c.move_to(540,325); c.line_to(540,795); c.stroke()     # the seam splits the lion
    rr(c,416,1190,96,170,22); fs(c,GOLD); c.set_source_rgb(*INK); c.arc(464,1258,17,0,7); c.fill(); c.move_to(456,1262); c.line_to(448,1312); c.line_to(480,1312); c.line_to(472,1262); c.fill()
    im=arr(s)[...,:3]
    y=np.arange(H)[:,None,None]; x=np.arange(W)[None,:,None]
    glow=np.clip(1-y/900,0,1)**1.6; im=im*(.80+.25*glow)+np.array([30,14,70.])*glow*.9
    d=np.hypot((x-600)/760,(y-1000)/1150); return np.clip(im*(1.12-.42*np.clip(d,0,1.3)),0,255)

def pickhand():
    a=cv2.imread(K+"h7.jpg")[1650:2040,860:1449].astype(np.float32); h,w=a.shape[:2]      # hand x 930.., cuff 1245, sleeve 1304
    bg=np.median(a[:30,-60:].reshape(-1,3),0); d=np.abs(a-bg).sum(2); al=np.clip((d-26)/40,0,1)
    blu=(a[...,0]>a[...,2]+6)&(a.sum(2)>480); al[blu]=0
    X=np.arange(w)[None,:].repeat(h,0); Y=np.arange(h)[:,None].repeat(w,1)
    al[(X<62)]=0; al[(X<75)&(Y<48)]=0
    m=X>=1245-860
    al[m]=0
    o=np.dstack([a,al*255])
    # the pen turns to steel
    yel=(a[...,2]>200)&(a[...,1]>140)&(a[...,0]<110)&(X<385); g_=a.mean(2)
    o[yel,:3]=np.stack([np.clip(g_*1.12,0,255)]*3,-1)[yel]*np.array([1.0,.97,.93])
    # the crumbs of the paper corner stay out
    n,l,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8)); k=1+st[1:,4].argmax(); o[...,3]*=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3)))
    al=o[...,3]/255; core=cv2.erode(al,np.ones((3,3)))[...,None]; rim=cv2.GaussianBlur(cv2.dilate((al>.5).astype(np.float32),cv2.getStructuringElement(2,(9,9))),(0,0),.9); rim[:,383:]=al[:,383:]   # a full outline, no pale fringe
    ink=np.array([33,29,40.]); o[...,:3]=o[...,:3]*core+ink*(1-core); o[...,3]=np.maximum(rim,al)*255; return o
def pick(im,kx=464,ky=1262,turn=0):
    o=pickhand(); s,c=surf(); x0,y0=kx+95-70,ky+75-65                # crop's pen end (~70,62) sits here
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_width(17); c.move_to(x0+88,y0+82); c.line_to(kx+4,ky+6); c.stroke()
    c.set_source_rgb(.74,.76,.78); c.set_line_width(8); c.move_to(x0+88,y0+82); c.line_to(kx+4,ky+6); c.stroke()
    im=over(im,s); s,c=surf(); xs=x0+385; ys=y0+92                      # black shirt cuff, white sleeve
    c.rectangle(xs-2,ys+8,52,200); fs(c,(.10,.10,.12),7); c.rectangle(xs+48,ys-8,W-xs,232); fs(c,(.95,.94,.91),8)
    c.set_source_rgb(.80,.79,.78); c.rectangle(xs+54,ys+178,W-xs,40); c.fill()
    im=paste(im,o,x0,y0); return over(im,s)

HAIR=None
def eyes(f):                                                           # the two irises' centres: dark blobs in the eye band
    a=cv2.imread(K+"c/%03d.png"%f); return a
def key(a):
    b,g_,r=[a[...,i].astype(np.float32) for i in range(3)]; ex=g_-np.maximum(b,r); al=1-np.clip((ex-18)/60,0,1)
    a=a.astype(np.float32); a[...,1]=np.minimum(a[...,1],np.maximum(b,r)+6); return np.dstack([a,al*255])
def dad(f):
    """clip frame, hair crown (cut by the clip's own top edge) taken from frame 84, placed by a feature fit on the face"""
    a=cv2.imread(K+"c/%03d.png"%f); r=cv2.imread(K+"c/084.png"); o=cv2.SIFT_create(4000); ga,gr=[cv2.cvtColor(v,6) for v in (a,r)]
    ma=np.zeros_like(ga); mr=np.zeros_like(gr); hy=int(720*.62); ma[:hy]=255; mr[:300,450:830]=255
    k1,d1=o.detectAndCompute(gr,mr); k2,d2=o.detectAndCompute(ga,ma); q=[m for m,n in cv2.BFMatcher().knnMatch(d1,d2,k=2) if m.distance<.75*n.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k1[m.queryIdx].pt for m in q]),np.float32([k2[m.trainIdx].pt for m in q]),ransacReprojThreshold=4); s=math.hypot(M[0,0],M[1,0]); print(f,"matches",len(q),"in",int(inl.sum()),"scale %.3f"%s)
    P=160; M=M.copy(); M[1,2]+=P; top=cv2.warpAffine(key(r),M,(1280,720+P),flags=cv2.INTER_CUBIC); full=np.zeros((720+P,1280,4),np.float32); full[P:]=key(a)
    j=P+7; full[:j]=np.clip(top[:j],0,255); full[:j,:380]=0; full[:j,1000:]=0; return full,P
def booth(b=1.55):
    im=cv2.resize(cv2.imread(K+"r12.png"),(W,H)).astype(np.float32); s,c=surf()
    im[1080:1290,750:960]=im[1080:1290,390:600].copy()  # the soot handprint of another episode on the wall
    return np.clip(im*b+6,0,255)
def table(im,y):
    s,c=surf(); c.rectangle(-20,y,W+40,46); fs(c,(.47,.24,.15),9); c.rectangle(-20,y+46,W+40,H); fs(c,(.30,.14,.09),9); c.set_source_rgb(*GOLD); c.rectangle(0,y+62,W,8); c.fill(); return over(im,s)
def room(f,sc,cx,by,b=1.55):
    im=booth(b); d,P=dad(f); al=d[...,3]; d=cv2.resize(d,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC).clip(0,255)
    col=np.where(al[P+40:P+300].max(0)>200)[0]; fx=(col[0]+col[-1])/2
    return table(paste(im,d,int(cx-fx*sc),int(by-(720+P)*sc)),by)
def leaves(im,gap,dim=.62):
    D=door(); w=(W-gap)//2; L=cv2.resize(D[:,:540],(w,H),interpolation=cv2.INTER_AREA); Q=cv2.resize(D[:,540:],(w,H),interpolation=cv2.INTER_AREA); im=im.copy(); im[:,:w]=L*dim; im[:,W-w:]=Q*dim
    im[:,w-12:w]=(18,14,20); im[:,W-w:W-w+12]=(18,14,20); return im
def palm(flip):
    """the library's open hand seen from the back (its two palm creases closed), the thief's skin"""
    a=cv2.imread(K+"r9.png",-1); sk=np.array(np.median(a[180:200,90:120,:3].reshape(-1,3),0)); b=a[...,:3].copy()
    cv2.polylines(b,[np.int32([[60,158],[100,136],[152,112]])],False,sk.tolist(),17,cv2.LINE_AA); cv2.polylines(b,[np.int32([[182,136],[156,152],[148,178],[150,206]])],False,sk.tolist(),25,cv2.LINE_AA)
    a[...,:3]=b; x=a.astype(np.float32); skin=(x[...,2]>200)&(x[...,0]>110)&(x[...,2]>x[...,0]+20); t=np.array([125,157,205.]); x[skin,:3]*=t/sk
    x[(x[...,1]>x[...,2]+20)&(x[...,3]>0),3]=0; x[238:]=0
    return x[:,::-1] if flip else x
def armsup(im,y=1240,xl=20,xr=1060,s=1.32):
    for flip in (0,1):
        p=palm(flip); p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).clip(0,255); h,w=p.shape[:2]; x=xr-w if flip else xl; wx=x+int((.70 if not flip else .30)*w); yy=y+int(.86*h)
        im=paste(im,p,x,y); q,c=surf(); c.save(); c.translate(wx,yy); c.rotate((1 if flip else -1)*-.10)
        c.move_to(-112,34); c.line_to(112,34); c.line_to(150,900); c.line_to(-150,900); c.close_path(); fs(c,(.95,.94,.91),9)
        rr(c,-98,-14,196,56,8); fs(c,(.10,.10,.12),8); c.restore(); im=over(im,q)
    return im
def bub(im,text,box,tip,w=200):
    s,c=surf(); c.scale(2,2); speech.series_look(); k=Ctx(c,0); rows,size,font,bw,bh=speech._metrics(k,text,False,w); x,y=box; speech._paint(k,(x,y,x+bw,y+bh),tip,rows,size,font); print(text,round(bw),round(bh)); return over(im,s)
def street(f,sign=None):
    im=cv2.resize(cv2.imread(K+f),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    if sign:
        s,c=surf(); x,y,k=sign; c.translate(x,y); c.scale(k,k); c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(-60,-40); c.line_to(0,-95); c.line_to(60,-40); c.stroke(); rr(c,-105,-42,210,88,12); fs(c,(.80,.13,.14),7)
        c.select_font_face("Lilita One"); c.set_font_size(66); e=c.text_extents("OPEN"); c.move_to(-e.width/2-e.x_bearing,24); c.set_source_rgb(1,.97,.9); c.show_text("OPEN"); im=over(im,s)
    return im
if __name__=="__main__":
    S={}; S[1]=pick(door()); S[2]=leaves(room(115,.80,540,1290),500)
    S[3]=leaves(room(140,1.25,540,1290),900,.45); a=room(172,1.25,540,1290); S[4]=a
    S[5]=bub(armsup(a),"...Are you open?",(196,656),(270,790)); S[6]=bub(armsup(a),"No.",(24,318),(174,346))
    S[7]=pick(door(),turn=1); S[8]=street("r7.png"); S[9]=street("r5.png",(400,1010,1.0))
    for i,v in S.items(): cv2.imwrite(OUT+"s%d.png"%i,np.clip(v,0,255).astype(np.uint8))
    LAB=["0-2.5","2.5-4","4-5","5-7","7-8.2","8.2-9","9-10.5","10.5-11.2","11.2-12"]; T=[]
    for i in S:
        t=cv2.resize(cv2.imread(OUT+"s%d.png"%i),(480,853),interpolation=cv2.INTER_AREA); f=np.full((913,500,3),255,np.uint8); f[50:903,10:490]=t; cv2.putText(f,"%d   %s s"%(i,LAB[i-1]),(12,36),0,.95,(30,30,30),2,cv2.LINE_AA); T.append(f)
    cv2.imwrite(OUT+"Were_Closed_kadrai_v1.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:]+[np.full_like(T[0],255)])]))
