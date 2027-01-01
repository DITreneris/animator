"""The window sheet taken apart: one window nailed to the wall, Filipe alone in front of it. fig(n) = Filipe of pose n in the plate's own place; plate(b) = the window, b = the lower sash's bottom rail (cell px)"""
import cv2,numpy as np
from sheets import cell
import cairo
_={}
X0,X1,Y0,Y1=318,532,30,326                                                     # the window's box in a padded cell
def gray(q): c=q[...,:3]/np.maximum(q[...,3:],.02); mx,mn=c.max(2),c.min(2); return (q[...,3]>.35)&(mx>78)&(mx<150)&(mx-mn<17)
def off(n):
    """how far this cell's window sits from the plate's: measured on the right stile, which nobody covers"""
    a=cell("langas",16)[:,:,:3].sum(2); b=cell("langas",n)[:,:,:3].sum(2); t=a[60:300,494:530].astype(np.float32); r=cv2.matchTemplate(b[45:315,480:544].astype(np.float32),t,cv2.TM_SQDIFF); y,x=np.unravel_index(r.argmin(),r.shape); return 494-(480+x),60-(45+y)
def fig(n):
    if n in _: return _[n]
    q=cell("langas",n).copy(); g=gray(q); box=np.zeros(g.shape,bool); box[Y0:Y1,X0-6:]=1; g&=box; g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); c=q[...,:3]/np.maximum(q[...,3:],.02); warm=((c[...,2]-c[...,0]>22)|(c.min(2)>165))&(q[...,3]>.3)
    near=cv2.dilate(g,np.ones((9,9),np.uint8))>0; gold=(c[...,2]-c[...,0]>70)&(c[...,2]<215)&box&(q[...,3]>.3); keep=(q[...,3]>.02)&~(g>0)&~(near&~(cv2.dilate(warm.astype(np.uint8),np.ones((7,7),np.uint8))>0))
    k,l,s,ce=cv2.connectedComponentsWithStats(keep.astype(np.uint8)); b=1+int(np.argmax(s[1:,4])); m=(l==b)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))&(g==0); e=np.ones((4,4),np.uint8); m&=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,e),np.ones((3,3),np.uint8))|(1-box.astype(np.uint8)); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)[...,None]; q=q*np.where(box[...,None],al,1); dx,dy=off(n); _[n]=cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(q.shape[1],q.shape[0])); return _[n]
def plate(b=None):
    q=cell("langas",16).copy(); m=np.zeros(q.shape[:2],np.uint8); m[Y0:Y1,X0:X1]=1; k,l,st,_c=cv2.connectedComponentsWithStats(((q[...,3]>.3)&(m>0)).astype(np.uint8)); m=cv2.dilate((l==1+int(np.argmax(st[1:,4]))).astype(np.uint8),np.ones((3,3),np.uint8))|((l>0)&(st[l,4]>30)&(np.arange(q.shape[1])[None]>X0+20)).astype(np.uint8); q*=m[...,None]
    if b is None: return q
    h,w=q.shape[:2]; k=4; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*k,h*k); c=cairo.Context(s); c.scale(k,k); c.set_line_join(cairo.LINE_JOIN_ROUND)          # the lower sash: two stiles and the bottom rail
    sl=-.035; Y=lambda x,y:y+(x-420)*sl; xl,xr,t=355,494,172
    def poly(p):
        for i,(x,y) in enumerate(p): (c.move_to if i==0 else c.line_to)(x,Y(x,y))
        c.close_path(); c.set_source_rgb(.44,.45,.47); c.fill_preserve(); c.set_source_rgb(.09,.08,.09); c.set_line_width(2.2); c.stroke()
    if b>t+16: poly(((xl,t),(xl+9,t),(xl+9,b-12),(xl,b-12))); poly(((xr-9,t),(xr,t),(xr,b-12),(xr-9,b-12)))
    poly(((xl,b-13),(xr,b-13),(xr,b),(xl,b))); s.flush(); a=np.ndarray((h*k,w*k,4),np.uint8,s.get_data()).astype(np.float32); a[...,3]/=255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); return a+q*(1-a[...,3:])
if __name__=="__main__":
    print({n:tuple(int(v) for v in off(n)) for n in range(1,17)}); T=[]
    for n in range(1,17): q=fig(n); T.append((q[...,:3]+np.float32((90,150,60))*(1-q[...,3:])).clip(0,255).astype(np.uint8))
    for b in (258,215,None): q=plate(b); T.append((q[...,:3]+np.float32((60,40,90))*(1-q[...,3:])).clip(0,255).astype(np.uint8))
    T.append(T[-1]*0); T=[cv2.resize(t,(368,307),interpolation=cv2.INTER_AREA) for t in T]; cv2.imwrite("/dev/shm/ws.png",np.vstack([np.hstack(T[i:i+5]) for i in range(0,20,5)]))
