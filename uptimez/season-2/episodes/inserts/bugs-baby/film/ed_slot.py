import paths
import sys; import slot as SL; from slot import *; import stk
_MC={}
def mach(l,b,V):
    q=(l,b,V)
    if q not in _MC:
        z,fx,fy,ty=V; SC.LEVER=(950,5000); SC.CASINO_STATE[0]='rest'; SC.CASINO_COUNTER[0]=' '; SC.CASINO_WIN[0]=(l,b); S_=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(S_); c.translate(540-fx*z,ty-fy*z); c.scale(z,z); SC.casino_insert(c); S_.flush(); _MC[q]=np.ndarray((1920,1080,4),np.uint8,S_.get_data())[...,2::-1].astype(np.float32).copy()
    return _MC[q]
def shot(t,V,g=0,fly=False,pour=None):
    z,fx,fy,ty=V; lose=t>=60; k=(1,13) if lose and int(t)%4<2 else (1,6) if lose else (0,(0,6,13)[int(t/3)%3]); a=mach(*k,V).copy(); X=lambda x:540+(x-fx)*z; Y=lambda y:ty+(y-fy)*z
    for r in range(3):
        o,bl=pos(r,t); w_,h_=RW_*z,RH*z; q=cv2.resize(SL.reel(r,o,bl),(int(round(w_)),int(round(h_))),interpolation=cv2.INTER_CUBIC); hh,ww=q.shape[:2]; m=np.zeros((hh,ww),np.float32); cv2.rectangle(m,(int(8*z),int(8*z)),(ww-int(9*z),hh-int(9*z)),1,-1); m=cv2.GaussianBlur(m,(0,0),z)
        x,y=int(round(X(X0+r*(RW_+GAP)))),int(round(Y(CY))); x0,x1,y0,y1=max(0,x),min(1080,x+ww),max(0,y),min(1920,y+hh)
        if x1>x0 and y1>y0: u=m[y0-y:y1-y,x0-x:x1-x,None]; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-u)+q[y0-y:y1-y,x0-x:x1-x].clip(0,255)*u
    def f(c):
        c.translate(540-fx*z,ty-fy*z); c.scale(z,z); st=lambda w=8:(c.set_source_rgb(*INK_),c.set_line_width(w),c.stroke())
        if 44<=t<58 or lose:
            for r in(range(3) if lose else(2,)): SC.rr(c,X0+r*(RW_+GAP)-5,CY-5,RW_+10,RH+10,20); c.set_source_rgb(*INK_); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*(hx('ff3b4e') if lose else GOLD_)); c.set_line_width(11); c.stroke()
        y0=CY+RH+GAP*3.2; SC.rr(c,500-640*.42,y0,640*.84,640*.16,19); c.set_source_rgb(*hx('0c1020')); c.fill_preserve(); st()
        if not lose: SC.text(c,'$1,000,000',500,y0+51,74,hx('8df0a0') if int(t/2)%4 else hx('3b7a4c'))
        else: SC.text(c,'-$1,000,000',500,y0+51,70,(1,.25,.28))
        an=math.radians(6+118*g); bx,by=950,880; ex,ey=bx+300*math.sin(an)*.42+20,by-300*math.cos(an)
        SC.rr(c,bx-22,by-30,44,90,14); c.set_source_rgb(*hx('c9d2de')); c.fill_preserve(); st(6)
        for w,q in((26,INK_),(14,hx('dde4ee'))): c.move_to(bx,by); c.line_to(ex,ey); c.set_source_rgb(*q); c.set_line_width(w); c.set_line_cap(1); c.stroke()
        c.new_path(); c.arc(ex,ey,42,0,7); c.set_source_rgb(*hx('e0263c')); c.fill_preserve(); st(8)
        if fly: flyb(c,ex-2,ey-(62 if g<.5 else 40),190,lid=.45 if g<.15 else .1,rot=-.25*math.sin(math.pi*g))
        if pour is not None:
            L=[]
            for (t0,vx,vy,w,ro) in BUGS:
                d=pour-t0
                if d>0: s=min(1,.25+d/9); L.append((s*w,500+vx*d*1.5,1455+vy*d*.9+1.55*d*d,ro+math.sin(d)*.15))
            for w,x_,y_,ro in sorted(L): flyb(c,x_,y_,w,lid=.1,rot=ro)
    o=stk.lay(f); return (a*(1-o[...,3:]/255)+o[...,:3]).clip(0,255).astype(np.uint8)
WIDE=(1.12,560,1000,960); LEV=(2.05,880,740,860); REEL=(1.52,505,800,860); ONE=(3.1,690,728,860)
def money(c):
    for r in range(3):
        x=540+(r-1)*300; c.save(); c.translate(x,700+(-26 if r==1 else 12)); c.rotate((-.09,0,.09)[r]); SC.rr(c,-132,-160,264,320,30); c.set_source_rgb(*SC.CREAM); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(14); c.stroke(); flyb(c,0,-8,224,lid=.12); c.restore()
    SC.text(c,'-$1,000,000',540,1080,156,(.90,.10,.18),stroke=26,scol=INK_)
MON=None
def fr(g):
    global MON
    t=g-420
    if g<432: q=min(1,max(0,(t-3)/6)); return shot(t,LEV,g=q*q*(3-2*q) if t<9 else 1+.05*math.sin((t-9)*2),fly=True)
    if g<464: return shot(t,REEL,g=max(0,1-(t-12)/6))
    if g<484: return shot(t,ONE)
    if g<496:
        if MON is None: MON=stk.lay(money)
        return stk.sticker(MON,g-484,('ffc21f','ffd75a','ffffff'),880)
    return shot(76+(g-496),WIDE,pour=66+(g-496)*1.5)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(fr(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((420,425,430,433,446,449,464,470,481,488,497,511))]; w.save('view/es.png')
    else:
        from multiprocessing import Pool
        def one(g): Image.fromarray(fr(g)).save(f'pov/cut/{g:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(420,512),4))
