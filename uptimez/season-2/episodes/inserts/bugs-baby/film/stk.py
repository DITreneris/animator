# the "sticker": a frozen cut-out with a thick white edge on a bright ground with speed lines
import paths
import cairo,cv2,numpy as np,math
VW,VH=1080,1920
_h=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def lay(fn):
    S=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(S); fn(c); S.flush(); return np.ndarray((VH,VW,4),np.uint8,S.get_data()).astype(np.float32)[...,[2,1,0,3]].copy()
def ground(j,c1,c2,c3,cy):
    def f(c):
        c.set_source_rgb(*_h(c1)); c.paint(); c.translate(540,cy); c.rotate(.0035*j)
        for a in range(14): t=a*math.pi/7; c.move_to(0,0); c.line_to(2400*math.cos(t),2400*math.sin(t)); c.line_to(2400*math.cos(t+.22),2400*math.sin(t+.22)); c.close_path()
        c.set_source_rgb(*_h(c2)); c.fill()
        r=np.random.RandomState(5+j//2%3)
        for n in range(46):
            t=n*2*math.pi/46+r.uniform(-.05,.05); r0=r.uniform(720,1000); w=r.uniform(.008,.022); c.move_to(r0*math.cos(t)*.86,r0*math.sin(t)*1.12); c.line_to(2300*math.cos(t-w),2300*math.sin(t-w)); c.line_to(2300*math.cos(t+w),2300*math.sin(t+w)); c.close_path()
        c.set_source_rgb(*_h(c3)); c.fill()
    return lay(f)[...,:3]
def sticker(L,j,cols,cy=960,edge=17,pop=1.22):          # L = premultiplied rgba layer, j = picture since the cut
    k=(pop,1+(pop-1)*.45,.97,.97)[j] if j<4 else 1; ro=(.7,-.5)[j//6%2]; M=cv2.getRotationMatrix2D((540,cy),ro,k); L=cv2.warpAffine(L,M,(VW,VH),flags=cv2.INTER_CUBIC).clip(0,255)
    a=L[...,3]/255; K=cv2.getStructuringElement(2,(2*edge+1,)*2); w=np.clip(cv2.GaussianBlur(cv2.dilate(a,K),(0,0),2.0)*3-1,0,1); sh=cv2.warpAffine(w,np.float32([[1,0,14],[0,1,20]]),(VW,VH))*.45
    o=ground(j,*cols,cy); o=o*(1-sh[...,None])+np.array([25,8,30])*sh[...,None]; o=o*(1-w[...,None])+255*w[...,None]; return (o*(1-a[...,None])+L[...,:3]).clip(0,255).astype(np.uint8)
