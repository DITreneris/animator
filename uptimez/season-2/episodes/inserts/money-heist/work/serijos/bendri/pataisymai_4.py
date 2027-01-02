"""Going Down with the continuity fixes of jungtys.md, tried and seen; s4/gd_film.py itself is not touched. The same commands as gd_film.py:
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_4.py OUT.mkv a-b | python3 pataisymai_4.py SHEET.png t,t,t
Each fix is one block; to leave one out, delete its block. To take one into gd_film.py for good, copy the block."""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/s4"); sys.path.insert(0,"/home/claude/ag/heist/serijos/bendri"); _src="/home/claude/ag/heist/serijos/s4/gd_film.py"
import gd_film as G,cv2,math,numpy as np,gd_v4 as K4,gd_v2 as K2; b=G.b
# 1. the rope's cut end: pose krenta 2 has drawn its own, the second one (fray) looked like a brush; the poses of sheet virve, cut flat, get that same drawn end   1.06-2.24 s
def hang(im,sheet,n,y0,x,y,k=.43):
    p=K4.cutcell(sheet,n,y0); c=np.where(p[y0+2:y0+14,:,3].mean(0)>.4)[0]; im=K4._st(im,p,k,c.mean(),y0,x,y)
    if sheet=="krenta": return im
    e=b.cell("krenta",2)[94:136,290:336].copy(); return K4._st(im,e,k,22.8,42,x,y+1.5)
G.hang=hang
# 2. the long rope does not vanish when Cain catches him: it falls on, out of the picture   2.52-3.0 s
def thin(c,P):
    """the rope as thin as the one in his hands: ink, hemp, twist lines"""
    for lw,col in ((8.5,G.INK),(5.,(.80,.60,.33))): c.new_path(); [c.line_to(*p) for p in P]; c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    for (x0,y0),(x1,y1) in zip(P[::1],P[1:]): d=math.hypot(x1-x0,y1-y0) or 1; n=(x1-x0)/d,(y1-y0)/d; x,y=(x0+x1)/2,(y0+y1)/2; c.move_to(x-n[1]*2.2-n[0]*2,y+n[0]*2.2-n[1]*2); c.line_to(x+n[1]*2.2+n[0]*2,y-n[0]*2.2+n[1]*2); c.set_source_rgb(.50,.33,.14); c.set_line_width(1.5); c.stroke()
A0=G.A
def A(t):
    im=A0(t); u=t-G.T["grab"]
    if not 0<=u<.50: return im
    y=575+150*u+1650*u*u; r=.5*u; Q=[(0,0),(-34,40),(40,70),(4,118),(-26,158),(30,176),(8,224)]; P=[]
    for i in (0,3):
        for s in np.linspace(0,1,19): z=1-s; P.append(tuple(sum(w*q[j] for w,q in zip((z**3,3*z*z*s,3*z*s*s,s**3),Q[i:i+4])) for j in (0,1)))
    P=[(74+x_*math.cos(r)-y_*math.sin(r)*.4,y+y_*math.cos(r)) for x_,y_ in P]; return K4._pt(im,lambda c:thin(c,P))
G.A=A
# 3. one yellow mug in the house, hers: Don drinks from the white cup of his own drawing (the recoloured one had also dyed his shirt)   15.7-16.7, 20.3-23.1 s
b.don_mug=b.don
# 4. the sticker says YES. while he catches the bag too (pose 507 had letters of nothing), behind his thumb and sleeve   18.22-18.56 s
def caught():
    p=K2.g(507).copy()
    def f(c): c.move_to(60,80); [c.line_to(*q) for q in ((140,80),(140,122),(121,132),(117,149),(60,149))]; c.close_path(); c.clip(); c.translate(108,142); c.rotate(-.50); c.scale(.86,1); c.arc(0,0,17,0,7); c.set_source_rgb(.12,.25,.62); c.fill(); c.arc(0,0,17,-1.2,1.6); c.set_source_rgb(.80,.15,.17); c.set_line_width(3); c.stroke(); c.arc(0,0,14,0,7); c.set_source_rgb(.98,.97,.93); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(13); e=c.text_extents("YES."); c.move_to(-e.width/2-e.x_bearing,4.5); c.set_source_rgb(*G.INK); c.show_text("YES.")
    im=K2._pt(p[...,:3].copy(),f,1); p[...,:3]=np.where(p[...,3:]>.95,im,p[...,:3]); return p
HP=caught(); sit0=K4.sit
def sit(im,n,x,y,frac=.62,k=.45,rot=0): return sit0(im,n,x,y,frac,k,rot) if n!=507 else K4._st(im,HP,k,HP.shape[1]*.45,HP.shape[0]*frac,x,y,rot)
G.sit=sit
# 5. her mug is the round one of film 3 (s3/v2/os3_scena.py, puodelis), the same size and place; film 4 had a square box   1.06-23.1 s
def cup(im,x,y):
    Y,INK=(.87,.67,.26),G.INK
    def f(c):
        c.translate(x,y)
        for col,lw in ((INK,7.4),(Y,3.6)): c.new_path(); c.arc(14.5,-13.5,7.6,0,7); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
        c.new_path(); c.move_to(-13,-27); c.line_to(-13,-3); c.curve_to(-13,.6,-11,1,-8,1); c.line_to(8,1); c.curve_to(11,1,13,.6,13,-3); c.line_to(13,-27); c.close_path(); b.fill(c,Y,2.6)
        c.rectangle(-9.5,-20,3.4,16); c.set_source_rgb(.95,.80,.42); c.fill(); c.rectangle(8,-21,3.6,20.5); c.set_source_rgb(.76,.55,.18); c.fill(); c.save(); c.translate(0,-26.6); c.scale(1,.27); c.arc(0,0,13,0,7); c.restore(); b.fill(c,(.29,.16,.10),2.4)
    return K4._pt(im,f)
b.cup=cup
# 6. the loose long end in her close-up is the same twisted rope as in her hands (film 3's function), not a flat strip   0.46-0.80 s
sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v2"); import os3_virve; os3_virve.i_going_down(G)
import os
if os.environ.get("MUTE"): G.LINES[:]=[]          # for cold viewers: no bubbles
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(_src).read().split('if __name__=="__main__":')[1]),G.__dict__)
