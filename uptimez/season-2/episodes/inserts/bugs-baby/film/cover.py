import paths
import sys; import kaz; from kaz import *; import stage as ST_, group as GR, stk
from bugs import flyc
def cov(don='300',Z=1.5,dx=522,dy=1725):
    def bg(c):
        c.set_source_rgb(*hx('1b2560')); c.paint()
        for a in range(12): th=a*math.pi/6+.1; c.move_to(540,980); c.line_to(540+2400*math.cos(th),980+2400*math.sin(th)); c.line_to(540+2400*math.cos(th+.26),980+2400*math.sin(th+.26)); c.close_path(); c.set_source_rgb(*hx('4a2f86' if a%2 else '2c3a86')); c.fill()
        c.rectangle(0,1330,1080,600); c.set_source_rgb(*hx('3a1a44')); c.fill(); c.rectangle(0,1330,1080,16); c.set_source_rgb(*hx('8a2f7e')); c.fill()
        c.save(); c.translate(560,1700); c.scale(560,70); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('5a2d66')); c.fill()
    def num(c):
        k0=.95; c.translate(540,672); c.scale(k0,.93); c.translate(-540,-(DY0+2*PY_))
        for w_,co in((122,'35100a'),(98,'ffcf45')):
            for k in range(4):
                c.new_path()
                for q,p in enumerate(dpath(k)): (c.line_to if q else c.move_to)(*p)
                c.set_line_join(1); c.set_line_cap(1); c.set_line_width(w_); c.set_source_rgb(*hx(co)); c.stroke()
        L=[]
        for k in range(4):
            P=dpath(k); s=[]
            for (ax,ay),(bx,by) in zip(P,P[1:]): n=2 if ay==by else max(1,round(abs(by-ay)/66)); s+=[(ax+(bx-ax)*q/n,ay+(by-ay)*q/n) for q in range(n)]
            if P[0]!=P[-1]: s.append(P[-1])
            L+=s
        for n,(x,y) in enumerate(sorted(L,key=lambda p:p[1])): flyc(c,x,y-4,104,lid=.1,wing_a=-.4,rot=(.10,-.08,.04)[n%3],mouth=(3,8)[n%2],arm=None)
    def happy(c):
        c.select_font_face('Lilita One'); c.set_font_size(178); t='HAPPY'; e=c.text_extents(t); c.move_to(540-e.width/2-e.x_bearing,392); c.text_path(t); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*hx('ffd21f')); c.fill()
    def grp(c):
        for w_,x in(('MAX',215),('KEVIN',655),('RUSH',440)): GR.put(c,w_,40,x,1500,.76,dim=.10)
    def fr(c):
        fx=lambda X:(X-640)*Z+dx+0; fy=lambda Y:dy+(Y-690)*Z; m=ST_.MIC[don]
        X=fx(m[0])-78; Y=fy(m[1])-10
        c.save(); c.translate(fx(0),fy(0)); c.scale(Z/2,Z/2); c.set_source_surface(ST_.load(don),0,0) if False else c.set_source_surface(S,0,0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        c.move_to(fx(m[0]+6),fy(m[1])); c.line_to(X+50,Y+30); c.set_source_rgb(*INK); c.set_line_width(18); c.set_line_cap(1); c.stroke(); flyc(c,X,Y,300,lid=.32,wing_a=-.7,rot=-.32,look=(.9,0),mouth=9)
    S=ST_.pic(don,40); o=stk.lay(bg)[...,:3]
    for f in(grp,num,happy,fr): L=stk.lay(f); a=L[...,3:]/255; o=o*(1-a)+L[...,:3]
    return Image.fromarray(o.clip(0,255).astype(np.uint8))
if __name__=='__main__':
    cov('200').save('../covers/bugs_baby_cover_v1.png')
