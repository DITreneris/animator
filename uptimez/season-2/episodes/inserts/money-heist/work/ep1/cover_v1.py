"""We're Closed: three covers. The film's own poses (his sheets) on a plain wall; no gun (season rule).   python3 cover_v1.py
A  he opens his arms, the boss sits right behind him   ARE YOU OPEN?
B  he leans on the sill, the same boss is in it         AND NOW?
C  he hangs over the boss's cards and waves             PERFETTO."""
import sys; A_=list(sys.argv); sys.argv=["x"]
import cv2,numpy as np,cairo
from sheets import cell
W,H=1080,1920; INK=(.13,.07,.06); GOLD=(1.,.80,.24); OUT="covers/"
def wall(c,g,y=1050): Y,X=np.mgrid[0:H,0:W]; a=np.clip(1-np.hypot(X-540,(Y-y)*.9)/1000,0,1)[...,None]**1.4*.85; return np.float32(c)*(1-a)+np.float32(g)*a
def up(q,k):
    """a small painted pose made big: smooth, then its ink line sharp again"""
    r=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); al=np.clip(r[...,3:],0,1); f=np.clip(r[...,:3]/np.maximum(al,.05),0,255)
    for s,g in ((k*.9,.9),(k*.45,.7)): f=np.clip(f+(f-cv2.GaussianBlur(f,(0,0),s))*g,0,255)
    f=cv2.bilateralFilter(f.astype(np.float32),0,26,k*.55); a=np.clip((al-.5)*max(1,k*.7)+.5,0,1); return np.dstack([f*a,a])
def put(im,p,x,y):
    """p at x,y (its left top corner)"""
    w=cv2.warpAffine(p,np.float32([[1,0,x],[0,1,y]]),(W,H)); return im*(1-w[...,3:])+w[...,:3]
def ink(im,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_line_join(1); fn(c); s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); return im*(1-a[...,3:]/255)+a[...,:3]
def title(im,*L):
    def f(c):
        c.select_font_face("Lilita One")
        for t,z,y in L: c.set_font_size(z); x=(W-c.text_extents(t).x_advance)/2; c.move_to(x,y); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()
    return ink(im,f)
def box(q,t=.5): a=q[...,3]>t; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; return xs[0],ys[0],xs[-1],ys[-1]
def dad(k):
    q=cell("dad8",1); x0,y0,x1,y1=box(q); return up(q[y0-4:y1+1,x0-4:x1+5],k)
def table(im,y):
    def f(c): c.rectangle(-20,y,W+40,H); c.set_source_rgb(.10,.36,.24); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.rectangle(-20,y,W+40,54); c.set_source_rgb(.45,.24,.13); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    return ink(im,f)
def low(p,n=500): r=np.median(p[-46:-6],0)[None]; r=cv2.GaussianBlur(r,(0,0),2.2); return np.vstack([p[:-6],np.repeat(r,n,0)])                  # his coat goes on below the drawing
def solo(q):
    """only the man: what is left of the window by his hair goes"""
    a=(q[...,3]>.45).astype(np.uint8); o=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(o); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32); return q*m[...,None]
def a_():
    im=wall((40,34,150),(70,66,226),900); d=low(dad(1.72)); im=put(im,d,540-d.shape[1]/2+190,690)
    q=up(cell("durys",13),4.55); x0,y0,x1,y1=box(q); return title(put(im,q,540-(x0+x1)/2-100,985-y0),("ARE YOU",190,400),("OPEN?",230,600))
def b_():
    im=wall((78,34,22),(150,80,46)); X,Y,w,h=455,730,575,900
    im=ink(im,lambda c:(c.rectangle(X,Y,w,h),c.set_source_rgb(.36,.06,.11),c.fill())); d=low(dad(1.66)); L=put(im,d,X+w/2-d.shape[1]/2+62,Y+175); im=im.copy(); im[Y:Y+h,X:X+w]=L[Y:Y+h,X:X+w]
    def fm(c):
        for lw,col in ((66,INK),(44,(.50,.52,.58))): c.rectangle(X,Y,w,h); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
        c.rectangle(X-50,Y+h-10,w+110,62); c.set_source_rgb(.58,.60,.66); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    im=ink(im,fm); q=up(cell("tarp",12),4.1); x0,y0,x1,y1=box(q); return title(put(im,q,-95-x0,880-y0),("AND",200,400),("NOW?",240,605))
def c_():
    im=wall((84,58,10),(160,124,30),1000); d=low(dad(1.72)); im=put(im,d,540-d.shape[1]/2+205,830); k=3.5; q=up(cell("virve",14),k); a=q[...,3]>.5; top=int(np.where(a.sum(1)>60*k/3.5*1.6)[0][0]); r=q[8:top-14].copy(); n=len(r); x_=int(np.median(np.where(a[20])[0])); r[:,:x_-34]=0; r[:,x_+34:]=0
    X=300-int(np.median(np.where(a[20])[0])); Y=560-top
    for m in range(1,6): im=put(im,r,X,Y+8-m*n)
    return title(put(im,q,X,Y),("PERFETTO.",205,435))
if __name__=="__main__":
    import os
    R={"A":a_(),"B":b_(),"C":c_()}
    sm=[]
    for n,i in R.items():
        i=np.clip(i,0,255).astype(np.uint8); cv2.imwrite(OUT+"were_closed_%s_v1.png"%n,i); t=cv2.resize(i,(120,213),interpolation=cv2.INTER_AREA); ov=i.copy(); cv2.rectangle(ov,(0,0),(W,240),(255,0,255),-1); cv2.rectangle(ov,(0,1670),(W,H),(0,0,255),-1); cv2.rectangle(ov,(940,760),(W,1720),(0,140,255),-1); ov=cv2.addWeighted(ov,.3,i,.7,0)
        c=np.full((1010,1080,3),245,np.uint8); c[10:970,10:550]=cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA); c[10:490,570:840]=cv2.resize(ov,(270,480),interpolation=cv2.INTER_AREA); c[510:990,570:930]=cv2.resize(i[240:1680],(360,480),interpolation=cv2.INTER_AREA); c[10:223,890:1010]=t; cv2.putText(c,n,(960,480),0,2.,(30,30,30),5,cv2.LINE_AA); sm.append(c)
    cv2.imwrite(OUT+"were_closed_ABC_v1.png",np.hstack(sm))
