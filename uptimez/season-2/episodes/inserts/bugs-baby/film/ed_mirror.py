import paths
import sys,vdrive; from vdrive import *; import mirz, stk
GL=[False]; _f=mirz.face; Gi=[0]
def face2(d,u):
    if not GL[0]:          # the same glints, with soft edges for the close shot
        d=d.copy()
        for n,(cx,cy) in enumerate(((810,631),(1085,629))):
            t=(u+n*.08)%1; m=(np.hypot(xx-cx,yy-cy)<94)&(d.max(2)<45); s=xx-cx+(yy-cy)*.6-(-150+300*t)
            for o,w,c_ in((0,13,'ffc95c'),(34,6,'ff8a3d')): al=(np.clip(w-np.abs(s-o)+.5,0,1)*m)[...,None]; d=d*(1-al)+np.array(hx(c_))*255*al
        return d.astype(np.float32)
    d=d.copy(); s=CT.city((-(Gi[0]-Z1+64)/256*1.6)%1).astype(np.float32)
    for n,(cx,cy) in enumerate(((810,631),(1085,629))):
        rr=np.hypot(xx-cx,yy-cy); m=(rr<96)&(d.max(2)<45); q=cv2.remap(s,((xx-cx)*3.4*(1+.5*(rr/96)**2)+960).astype(np.float32),((yy-cy)*3.0*(1+.5*(rr/96)**2)+470).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); d[m]=np.minimum(255,q[m]*1.15+6)
    return d
mirz.face=face2
def crop(g,x,y,z,ty):
    i=g-112; Gi[0]=min(i,255); c=close(i-Z1,Lip(g)).astype(np.float32); a=cv2.warpAffine(c,np.float32([[z,0,540-x*z],[0,z,ty-y*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
    a=cv2.bilateralFilter(a.astype(np.float32),9,30,5); return (a+.9*(a-cv2.GaussianBlur(a,(0,0),4))).clip(0,255).astype(np.uint8)
def medal(c):
    t=lambda w=12:(c.set_source_rgb(*INK),c.set_line_width(w),c.stroke())
    for s in(-1,1):
        for n in range(9,-1,-1):
            q=n/9; x=540+s*(70+330*q**.8); y=760-640*q+0; c.new_path(); c.save(); c.translate(x,y); c.rotate(-s*.48); c.scale(1,1.25); c.arc(0,0,50,0,7); c.restore(); c.set_source_rgb(*hx('ffd21f')); c.fill_preserve(); t(13)
            c.new_path(); c.arc(x-12,y-18,11,0,7); c.set_source_rgb(*hx('fff3b0')); c.fill()
    c.new_path(); c.arc(540,800,58,0,7); c.set_source_rgb(*hx('ffd21f')); c.fill_preserve(); t(14)
    for r,co,w in((345,'ffd21f',18),(272,'f5b81f',11)): c.new_path(); c.arc(540,1130,r,0,7); c.set_source_rgb(*hx(co)); c.fill_preserve(); t(w)
    c.new_path(); c.arc(540,1130,308,3.5,4.4); c.set_source_rgb(*hx('fff3b0')); c.set_line_width(26); c.set_line_cap(1); c.stroke()
    text(c,'U',540,1132,400,INK,900)
MED=None
def fr(g):
    global MED
    GL[0]=False
    if g<208: return crop(g,947,800,3.35,1290)
    if g<224:
        if MED is None: MED=stk.lay(medal)
        return stk.sticker(MED,g-208,('12a5b5','19bccb','c9fbff'),960)
    GL[0]=True; return crop(g,947,632,2.12,1090)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(fr(g)).resize((540,960)),(q*540,0)) for q,g in enumerate((194,204,214,232))]; w.save('view/em.png')
    else: [Image.fromarray(fr(g)).save(f'pov/cut/{g:03d}.png',compress_level=1) for g in range(192,240)]
