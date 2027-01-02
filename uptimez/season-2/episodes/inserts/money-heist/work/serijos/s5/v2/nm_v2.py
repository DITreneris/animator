"""Not Mine (money heist 5), kadrai v2.   . /tmp/cv/env.sh; for a in '1 2' '3 4' '5 6' '7 8' '9 10' '11 12' lapas; do python3 nm_v2.py $a; done
   -> st/NN.png, then Not_Mine_kadrai_v2.png (in pairs, so that one process stays under 1.8 GB)"""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v2")
from nm_base import *; import nm_base as NB
_st,_pt=NB._st,NB._pt; A5=NB.NMA
LAMP=(392,1790,2.03)                                         # the street lamp: nearest to us, its foot under the frame
def say(s,t,x,y,w,h,size,tip,bx,side="b"):
    """the series' bubble; tip: where its tail ends (1080 picture); bx: where the tail leaves the box, on its bottom (b) or its top (t)"""
    base=(bx,y+h if side=="b" else y); old=M.S.paint; M.S.paint=lambda i,f,z=1:M._paint(i,f,1); s.q=M.S.say(s.q,t,x,y,w,h,tip,size,base); M.S.paint=old; return s
# ---------- Filipe on the bonnet
@b.once
def hug2(n):
    """he hugs the bag (118 laughs, 507 clenches his teeth); the sheet's garbled sticker drawn again as in film 4"""
    if n==118: return hug()
    p=gg(n).copy()
    def f(c): c.translate(107,141); c.rotate(-.50); c.scale(.86,1); c.arc(0,0,17,0,7); c.set_source_rgb(.12,.25,.62); c.fill(); c.arc(0,0,17,-1.2,1.6); c.set_source_rgb(.80,.15,.17); c.set_line_width(3); c.stroke(); c.arc(0,0,14,0,7); c.set_source_rgb(.98,.97,.93); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(13); e=c.text_extents("YES."); c.move_to(-e.width/2-e.x_bearing,4.5); c.set_source_rgb(*INK); c.show_text("YES.")
    im=_pt(p[...,:3].copy(),f,1); p[...,:3]=np.where(p[...,3:]>.95,im,p[...,:3]); return p
def fseat(s,n,k=.50): p=hug2(n) if n in (118,507) else gg(n); return s.st(p,k,p.shape[1]*.45,p.shape[0]*.64,HX+4,HY+8)
def fwave(s,n=15,k=.395): return s.st(whole5(n),k,308,338,HX+2,HY+4)
# ---------- 1, 2, 5: the street, one standing camera
MUX=240
HOLE=1462                                                    # how high the bullet meets the post: the height of his level barrel in 1 and 2
MX0,MY0,MW=9,904,440
def street(im,lit,fil,mu):
    s=Shot(im,MX0,MY0,MW)
    if lit: glow(s)
    carin(s)
    if not lit: s.q=dusk(s.q)
    fil(s); man(s,*mu); lampin(s,*LAMP,lit); return s
def glow(s):
    """the lamp's light: it makes what it falls on warmer and brighter, in one flat step"""
    x,y,k=LAMP; z=k*s.k; L=DK.light(z)[:,::-1]; X,Y=s.X(x,y); m=cv2.warpAffine(L[...,3].copy(),np.float32([[1,0,X-(L.shape[1]-DK.LFX*z)],[0,1,Y-DK.LFY*z]]),(1080,1920)); m=np.clip(m/.2,0,1)[...,None]; yy=np.arange(1920,dtype=np.float32)[:,None,None]; gnd=np.clip((yy-s.X(0,1275)[1])*.5,0,1); s.q=s.q*(1-m)+(s.q*np.float32((1.02,1.16,1.30))+np.float32((4,16,30)))*m*gnd+(s.q*np.float32((.97,1.02,1.06))+np.float32((2,7,13)))*m*(1-gnd); return s
STREET=.52                                                   # behind the two men the lit windows are only a background
def n1():
    s=street(plate("A",lambda:hus(HALL,dim=STREET)),True,lambda s:fseat(s,118),("valo_pistoleta",1,MUX,1590,232))
    return say(s,"Who saw this?",310,640,520,156,80,s.X(287,1412),690).out()
def n2():
    def f(s): fwave(s); bagz(s,1,HX+2,HY+10)
    s=street(plate("A",lambda:hus(HALL,dim=STREET)),True,f,("valo_pistoleta",7,MUX,1590,232))
    return say(s,"Me.",44,640,250,160,96,s.X(97,1322),158).out()
# ---------- 3, 4, 8, 9: a window close
def box1(im,i,j,W=246,top=37): return Shot(im,CX[i]+WW/2-W/2,RY[j]-top,W)                 # the window, its ledge and the window under it
BY_=1004                                                     # where their bubbles hang: under the window
def n3():
    im=plate("B",lambda:hus(HALL-{(1,2)},dim=STREET,ppl=("otto:228","pat","boy","caino","suzan","don","robot","pam:8")))
    vx,up_=CX[1]+78,12
    def f(s):
        s.st(vale_sw(),.34,256,395,vx,b_(2)-14-up_); frontz(s,1,2,b.VDESK)
        s.pt(MIC)
        sx,sy=CX[1]+149,b_(2)-61-up_
        s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,18,26),(-1.05,20,27),(-2.1,20,27))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=box1(im,1,2); inroom(s,1,2,f); return say(s,"No comment.",250,BY_,580,176,92,s.X(vx,b_(2)-80-up_),505,"t").out()
def n4():
    im=plate("C",lambda:hus(HALL-{(1,2),(1,1)},dim=STREET,ppl=("otto:228","pat","valesw","caino","suzan","don","robot","pam:8")))
    def f(s): s.st(b.boy(),.235,530,720,CX[1]+78,b_(1)+1)
    def t(q):
        """the lamp is off; the game in front of him is not"""
        x,y=s.X(CX[1]+78,b_(1)-38); yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); r=np.exp(-(((xx-x)/(58*s.k))**2+((yy-y)/(66*s.k))**2))[...,None]; g=q.mean(2,keepdims=True); q=q*.34+g*.66; return q*(np.float32((.20,.13,.10))+r*np.float32((1.52,.92,.40)))+np.float32((16,7,3))*(1-r)
    s=box1(im,1,1); inroom(s,1,1,f,tone=t); return say(s,"I'm asleep.",270,BY_,540,176,92,s.X(CX[1]+80,b_(1)-52),520,"t").out()
# ---------- 5: the shot
NIGHT=(.66,.60,.58); FIG=(.90,.87,.86)                       # the street and the people in it once the lamp is out
def cloth(c,x,y,r,k=1.):
    """the cloth in the air: a small crumpled square"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); c.move_to(-15,-9); c.curve_to(-6,-15,4,-8,14,-13); c.curve_to(12,-4,19,2,15,12); c.curve_to(6,8,0,16,-9,11); c.curve_to(-17,12,-12,1,-15,-9); c.close_path(); fill(c,(.66,.86,.98),2.6); c.move_to(-7,-7); c.curve_to(-3,-1,-7,4,-4,9); c.move_to(5,-7); c.curve_to(3,-1,8,3,6,7); c.set_source_rgb(.38,.62,.82); c.set_line_width(2.2); c.stroke(); c.restore()
def spark(c,x,y,r0,r1,n,rot=0,col=(1,.84,.30),in_=(1,.97,.80)):
    for a,z,cc,w in ((r1,r0,col,3.2),(r1*.56,r0*.56,in_,0)):
        c.new_path(); [c.line_to(x+(a if i%2==0 else z)*np.cos(rot+np.pi*i/n),y+(a if i%2==0 else z)*np.sin(rot+np.pi*i/n)) for i in range(2*n)]; c.close_path(); fill(c,cc,w)
def puff(c,x,y,r,col=(.84,.87,.91)):
    for w in (1,0):
        for d,e,q in ((0,0,1.),(-.75,.3,.62),(.75,.25,.66),(.1,-.6,.7)):
            c.new_path(); c.arc(x+d*r,y+e*r,r*q,0,7)
            if w: c.set_source_rgb(.20,.20,.26); c.set_line_width(3.2); c.stroke()
            else: c.set_source_rgb(*col); c.fill()
def n5():
    """it went off while he wiped it: level, into the post; now it has kicked up, his cap with it"""
    lit=HALL-{(1,2),(1,1),(0,3),(1,3),(2,3),(0,2),(2,2),(2,4),"lift"}
    im=plate("D",lambda:hus(lit,dim=STREET,ppl=("otto:225","pat","boy","valesw","caino","suzan","don","robot","pam:8")))
    s=Shot(im,MX0,MY0,MW); carin(s); s.q=dusk(s.q,NIGHT); s.tint=FIG; fseat(s,507); s.tint=(.97,.95,.94); man(s,"issauna",24,MUX,1590,232,20000); s.tint=None
    x,y,k=LAMP; lampin(s,x,y,k,False,(y-HOLE)/k); gx,gy=x-76*k,y-385*k
    def f(c):
        for d,w,col in ((0,9.,INK),(0,4.6,(1,.97,.85))): c.move_to(MUX+93,HOLE+d); c.line_to(x-28,HOLE+d); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()       # the bullet's way, level from where the barrel was
        spark(c,x-25,HOLE,9,24,8,.2)
        for i,yy in enumerate((1396,1316,1236,1156)): c.move_to(x-22,yy+16); c.line_to(x-31-3*(i%2),yy+5); c.line_to(x-23,yy-2); c.line_to(x-32,yy-15); c.set_source_rgb(1,.90,.45); c.set_line_width(4); c.stroke()
    s.pt(f); R=np.random.default_rng(7)
    def gl(c):
        for a,d in ((-.95,58),(-.62,86),(-.30,48),(-.06,98),(.18,62),(.42,90),(.70,54),(.98,76)):
            X,Y=gx+a*58,gy+14+d*.72; z=7+5*R.random(); q=R.random()*6.28; c.new_path(); [c.line_to(X+z*np.cos(q+t_),Y+z*np.sin(q+t_)*(1.6 if t_==0 else .8)) for t_ in (0,2.3,4.2)]; c.close_path(); c.set_source_rgb(.72,.88,1.); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    def kick(c):
        for r in (76,86): c.new_path(); c.arc(MUX+5,1462,r,-.62,-.17); c.set_source_rgb(1,1,1); c.set_line_width(3.); c.stroke()      # the barrel jumped up from the line
        for q in ((MUX+90,1463,7.),(MUX+101,1459,5.4),(MUX+77,1385,2.6),(MUX+82,1374,3.6)): puff(c,*q)
    s.pt(gl); s.pt(lambda c:cloth(c,328,1552,.5,1.15)); s.pt(kick); return s.out()
# ---------- 6: whose coffee, out of which window, and why
COFF,COFH=(.545,.315,.155),(.80,.545,.31)
def drop(c,x,y,r,rot=0,st=1.5): c.save(); c.translate(x,y); c.rotate(rot); c.new_path(); c.move_to(0,-r*st*1.5); c.curve_to(r*.35,-r*.7,r,-r*.3,r,r*.25); c.arc(0,r*.25,r,0,np.pi); c.curve_to(-r,-r*.3,-r*.35,-r*.7,0,-r*st*1.5); c.close_path(); fill(c,COFF,2.6); c.restore()
def n6():
    """the bang throws her back, the full mug with her, before it is anywhere near her mouth; the coffee stays where it was going: out"""
    im=plate("E",lambda:hus({(0,0),(0,1),(2,1)},act={(0,0)},ppl=("otto:225","pat","boy","valesw","caino","suzan","don","robot")))
    PX,DY,RO=CX[0]+99,b_(0)-30,-9; rim=PX+14.6,DY-51.6
    def pam(s): p=clean("pam_08"); s.st(p,.56,75,p.shape[0],PX,DY,RO); frontz(s,0,0,b.DESK)
    s=Shot(im,84,160,322); inroom(s,0,0,pam); q0=s.q.copy()
    def path(u): return rim[0]-234*(1-(1-min(u,1.))**2)-6*max(0,u-1),rim[1]-5-240*u+611*u*u      # out of the mug to the left, past every sill, then down
    def fly(c,u,r,st=2.1,dx=0,dy=0,shine=True):
        """one lump of coffee on its way; the tail points to where it comes from"""
        (x,y),(x1,y1),(x2,y2)=path(u),path(u-.01),path(u+.01); q=np.arctan2(x1-x2,-(y1-y2)); drop(c,x+dx,y+dy,r,q,st)
        if shine and r>5.5: c.save(); c.translate(x+dx,y+dy); c.rotate(q); c.move_to(-r*.40,-r*.9); c.curve_to(-r*.62,-r*.3,-r*.66,r*.2,-r*.42,r*.62); c.restore(); c.set_source_rgb(*COFH); c.set_line_width(2.3); c.stroke()
    def cof(c):
        for u,r,st,dx,dy in ((.17,3.8,1.5,0,-16),(.20,3.4,1.5,2,18),(.40,4.2,1.5,5,-17),(.48,3.8,1.5,-2,24),(.58,4.4,1.5,-15,-8),(.66,3.8,1.5,15,10),(.81,4.,1.5,10,-4),(.94,3.8,1.5,8,2),(1.06,4.2,1.5,2,0)): fly(c,u,r,st,dx,dy,False)
        hx,hy,tx,ty,r=rim[0]-44,rim[1]-22,rim[0]+1,rim[1]+1,9.6; q=np.arctan2(tx-hx,-(ty-hy)); drop(c,hx,hy,r,q,np.hypot(tx-hx,ty-hy)/r/1.5); c.save(); c.translate(hx,hy); c.rotate(q); c.move_to(-r*.40,-r*.9); c.curve_to(-r*.62,-r*.3,-r*.66,r*.2,-r*.42,r*.62); c.restore(); c.set_source_rgb(*COFH); c.set_line_width(2.3); c.stroke()
        for u,r,st in ((.235,8.,1.9),(.372,9.6,2.3),(.495,11.4,2.2),(.635,9.8,2.3),(.745,7.6,2.0),(.85,6.8,1.7),(.95,6.2,1.6),(1.01,5.2,1.5)): fly(c,u,r,st)
    s.pt(cof); wall=np.zeros((1920,1080,1),np.float32); x0,x1=int(s.X(207,0)[0]),int(s.X(CX[0]+5,0)[0]); wall[:,x0:x1]=1; s.q=s.q*(1-wall)+q0*wall
    hx,hy=PX+15,DY-95
    s.pt(lambda c:([(c.move_to(hx+a*46,hy+e*46),c.line_to(hx+a*57,hy+e*57)) for a,e in ((-.99,-.14),(-.90,-.50),(-.66,-.82))],c.set_source_rgb(1,1,1),c.set_line_width(4.5),c.stroke())); return s.out()
def litter(s):
    """what the shot has left on the road, in one place for 7 and 10: the lamp's glass and his blue cloth"""
    def f(c):
        for i,(x,y) in enumerate(((176,1606),(202,1617),(221,1601),(236,1628),(253,1609),(268,1634),(286,1617))):
            z,q=5.2+1.3*(i%3),i*1.7; c.save(); c.translate(x,y); c.scale(1,.55); c.new_path(); [c.line_to(z*np.cos(q+a),z*np.sin(q+a)*(1.5 if a==0 else .9)) for a in (0,2.3,4.2)]; c.close_path(); c.restore(); c.set_source_rgb(.50,.62,.74); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.); c.stroke()
        c.save(); c.translate(338,1612); c.scale(1,.5); cloth(c,0,0,.35,1.05); c.restore()
    return s.pt(f)
# ---------- 7: he has found the bag, not the man
LENS=(254.4,112.4,19.6,29.2,.26)                             # the glass inside the drawing fk_205: middle, half axes, lean
def must205(s,lx,ly,k,hole=False):
    """Mr. Mustard bends over it; through the glass the sticker is big (hole: the bullet's hole is)"""
    p=gg(205); s.pt(lambda c:(c.save(),c.translate(lx-150*k,ly+232*k),c.scale(92*k,9*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); s.st(p,k,LENS[0],LENS[1],lx,ly); q=s.q; z=s.k*k; X,Y=s.X(lx,ly); cx,cy,a_,b_0,r=LENS
    m=M._paint(np.zeros((1920,1080,3),np.float32),lambda c:(c.save(),c.translate(X,Y),c.rotate(r),c.scale(a_*z,b_0*z),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255
    o=np.zeros_like(q); o[:]=np.float32((104,80,70) if hole else (52,82,34))
    if hole: o=_pt(o,lambda c:([(c.move_to(X,Y),c.line_to(X+40*z*np.cos(a),Y+40*z*np.sin(a)),c.set_source_rgb(*INK),c.set_line_width(3*z),c.stroke()) for a in (.5,1.9,3.5,5.2)],c.arc(X,Y,15.5*z,0,7),c.set_source_rgb(.66,.72,.82),c.fill(),c.arc(X-.6*z,Y-.6*z,12*z,0,7),c.set_source_rgb(.02,.02,.05),c.fill()),1)
    else: S_=DK.sticker(.40*s.k*k/1.6); o=_st(o,S_,1/s.k,S_.shape[1]/2,S_.shape[0]/2,lx-s.x0,ly-s.y0+2*k,-6,z=s.k); o=o*.88+np.float32((255,246,226))*.12
    s.q=q*(1-m)+o*m
    return s.pt(lambda c:(c.save(),c.translate(lx,ly),c.rotate(r),c.scale(k,k),c.move_to(8,-22),c.curve_to(15,-12,15,4,10,16),c.restore(),c.set_source_rgba(1,1,1,.75),c.set_line_width(2.2),c.stroke()))
def wet(c,x,y):
    """the coffee has landed: two drops jump off the bag on the side away from him, two fall from its bottom"""
    for dx,dy,q,r in ((50,-34,3.2,1.1),(59,-22,2.6,1.5),(-31,24,2.9,0),(29,31,2.9,0)): drop(c,x+dx,y+dy,q,r)
def n7():
    lit={(0,0),(0,1),(2,1)}; im=plate("F",lambda:hus(lit,ppl=("otto:225","pat","boy","valesw","caino","suzan","don","robot","pam:16")))
    s=Shot(im,-98,1106,336); carin(s); s.q=dusk(s.q,NIGHT); litter(s); s.tint=FIG; fseat(s,506); bagz(s,2,HX+2,HY+11); s.pt(lambda c:wet(c,HX+2,HY)); must205(s,84,1371,.54); s.tint=None
    s.pt(lambda c:[drop(c,x,y,r) for x,y,r in ((109,1146,5.0),(113,1179,3.8),(108,1211,4.4))])
    return say(s,"Whose is this?",44,250,520,166,76,s.X(7,1386),170).out()
# ---------- 8, 9: the two last windows
def n8():
    lit={(0,1),(2,1)}; im=plate("F8",lambda:hus(lit,ppl=("otto:225","pat","boy","valesw","don","robot","pam:16")))
    def f(s): s.st(clean("suzan_04"),.84,84,0,CX[2]+80,RY[1]+17)
    s=box1(im,2,1); inroom(s,2,1,f); return say(s,"Ask him.",330,BY_,430,176,96,s.X(CX[2]+92,RY[1]+92),540,"t").out()
CHAIR=[(303,720),(305,640),(310,609),(325,585),(340,575),(355,571.2),(370,569.6),(400,569.4),(500,569.4),(600,569.4),(626,569.6),(640,571.6),(655,575.4),(670,584.4),(685,606),(692,640),(694,720),(742,760),(744,960),(238,960),(240,760)]      # the armchair's own ink line in 4B.png
def n9():
    """after Tomas's rule (27 Dec): Cain is bald under a wig, and the wig jumps when he lies"""
    im=plate("G9",lambda:hus({(0,1)},act={(0,1)},ppl=("otto:225","pat","boy","valesw","suz4","don","robot","pam:16")))
    bald,wig=b.rgba(CG+"hug_bald.png").copy(),b.rgba(CG+"wig_front.png"); bald[1500:]=0
    def f(s):
        k=.074; x=CX[0]+86; y=RY[1]+84; s.st(bald,k,655,1160,x,y+8); frontz(s,0,1,CHAIR); s.st(wig,k,790,560,x+4,RY[1]+28,10)
        s.pt(lambda c:([(c.move_to(x+a,RY[1]+b0),c.line_to(x+a+d,RY[1]+b0+e)) for a,b0,d,e in ((-38,46,-9,4),(-36,34,-9,-2),(44,44,9,4),(46,31,9,-2))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=box1(im,0,1); inroom(s,0,1,f); return say(s,"Not mine!",250,BY_,580,190,112,s.X(CX[0]+86,RY[1]+84),520,"t").out()
# ---------- 10: the whole dark street
def lean(s,n,fx,fy,x,rot,lit=(.90,.84,.80),dark=(.30,.24,.22)):
    """Cain out of his side window, as in film 4, only lower: his front foot (fx,fy of the drawing) is on the window's edge at x; the moon is on what is outside, what is behind the glass is as dark as the room"""
    p=gg(n); z0=s.q.copy(); t0=s.tint; s.tint=lit; s.st(p,.50,fx,fy,x,b_(1)-7,rot); A_=s.q; s.q=z0.copy(); s.tint=dark; s.st(p,.50,fx,fy,x,b_(1)-7,rot); s.tint=t0
    f=CX[0]+4.4; xw=int(s.X(f,0)[0]); yb=int(s.X(0,b_(1)-3)[1]); A_[:,xw:]=s.q[:,xw:]; A_[yb:,xw:]=z0[yb:,xw:]; s.q=A_
    return s.pt(lambda c:(c.move_to(f,RY[1]+4),c.line_to(f,b_(1)-4),c.set_source_rgb(.050,.040,.075),c.set_line_width(4.2),c.stroke()))
NIGHT_=lambda: hus(set(),ppl=("otto:225","pat","boy","valesw","suz4","don","robot","pam:16"),top="open")
def n10(W=790,x0=-179,y0=340):
    """every window is dark; he has found the hole he made himself, and behind his back the owner reaches for the bag from four floors up"""
    s=Shot(plate("H",NIGHT_),x0,y0,W); carin(s); s.q=dusk(s.q,NIGHT); litter(s); lean(s,407,170,350,219,42); s.tint=FIG; fseat(s,506); bagz(s,2,HX+2,HY+11)
    x,y,k=LAMP; s.tint=(.74,.72,.72); lampin(s,x,y,k,False,(y-HOLE)/k); s.tint=FIG; must205(s,x-1,HOLE,.58,True); s.tint=None; return s.out()
# ---------- 11: what the camera saw
def sub(p,x0,y0,x1,y1): return p[y0:y1,x0:x1].copy()
def lionpic(ui=True,falling=True):
    """his lap, close: the sticker is off, a golden lion looks at us"""
    im=plate("H",NIGHT_); W=118.; x0,y0=HX+2-W/2,1273.; z=C/W
    s=Shot(im,x0,y0,W,sharp=False); s.q=cv2.GaussianBlur(s.q,(0,0),9); cx0,cx1,cy0,cy1=230,640,300,1000
    for n in ("back","dent"): s.st(sub(carp(n),cx0,cy0,cx1,cy1),.40,958-cx0,1010-cy0,X0,Y0)
    s.q=dusk(s.q,(.72,.66,.64)); p=whole5(16); a,b0,c_,d=b.box(p); q=sub(p,a-6,max(0,b0-6),c_+7,d+7); s.tint=(.97,.95,.94); s.st(q,.395,308-a+6,338-max(0,b0-6),HX+2,HY+4)
    bagz(s,4,HX+2,HY+10.5); s.tint=None
    if falling:
        S_=DK.sticker(.080*s.k); s.st(S_,1/s.k,S_.shape[1]/2,S_.shape[0]/2,HX+27,HY+24.5,-38); s.pt(lambda c:([(c.move_to(HX+a_,HY+12.5),c.line_to(HX+a_,HY+d_)) for a_,d_ in ((20,17),(27,14.5),(34,17))],c.set_source_rgba(1,1,1,.9),c.set_line_width(.9),c.stroke()))
    if ui: live(s)
    return s
def live(s):
    def u(c):
        c.set_source_rgb(.96,.95,.92); c.set_line_width(9); c.set_line_cap(0)
        for x,y,dx,dy in ((64,214,1,1),(C-64,214,-1,1),(64,1424,1,-1),(C-64,1424,-1,-1)): c.move_to(x+104*dx,y); c.line_to(x,y); c.line_to(x,y+104*dy); c.stroke()
        c.rectangle(98,250,222,84); fill(c,(.88,.12,.14)); c.arc(139,292,14,0,7); fill(c,(1,1,1)); c.select_font_face("Lilita One"); c.set_font_size(56); c.move_to(170,311); c.set_source_rgb(1,1,1); c.show_text("LIVE")
    s.q=_pt(s.q,u,1); return s
def n11(): return lionpic().out()
# ---------- 12: the club
def tvset(im,pic,x,y,w,h):
    """his television, the one of the approved first board (brown case, two aerials), on the table; x,y,w,h: the case"""
    sx,sy,sw,sh=x+26,y+26,w-52,h-78
    def body(c):
        for a_,b0 in ((w*.44,w*.20),(w*.56,w*.66)): c.move_to(x+a_,y+6); c.line_to(x+b0,y-58); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.move_to(x+a_,y+6); c.line_to(x+b0,y-58); c.set_source_rgb(.72,.74,.80); c.set_line_width(5); c.stroke(); c.arc(x+b0,y-58,9,0,7); fill(c,(.82,.84,.90),5)
        c.save(); c.translate(x+w/2,y+10); c.scale(58,26); c.arc(0,0,1,np.pi,0); c.restore(); fill(c,(.22,.13,.09),8)
        for a_ in (.16,.84): c.move_to(x+w*a_-17,y+h-6); c.line_to(x+w*a_-10,y+h+22); c.line_to(x+w*a_+10,y+h+22); c.line_to(x+w*a_+17,y+h-6); c.close_path(); fill(c,(.20,.12,.08),7)
        r=26; c.new_path(); [c.arc(*q) for q in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path(); fill(c,(.42,.25,.15),11)
        c.rectangle(x+14,y+h-44,w-28,30); c.set_source_rgb(.33,.19,.11); c.fill()
        for i in range(9): c.move_to(x+34+i*15,y+h-38); c.line_to(x+34+i*15,y+h-20); c.set_source_rgb(.20,.11,.07); c.set_line_width(5); c.stroke()
        for a_ in (w-44,w-86): c.new_path(); c.arc(x+a_,y+h-29,12,0,7); fill(c,(.80,.66,.38),5)
        c.rectangle(sx-6,sy-6,sw+12,sh+12); fill(c,(.05,.05,.07),5)
    im=_pt(im,body,1); m=_pt(np.zeros_like(im),lambda c:(c.new_path(),[c.arc(*q) for q in ((sx+sw-18,sy+18,18,-np.pi/2,0),(sx+sw-18,sy+sh-18,18,0,np.pi/2),(sx+18,sy+sh-18,18,np.pi/2,np.pi),(sx+18,sy+18,18,np.pi,1.5*np.pi))],c.close_path(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255
    o=np.zeros_like(im); o[sy:sy+sh,sx:sx+sw]=cv2.resize(pic,(sw,sh),interpolation=cv2.INTER_AREA); im=im*(1-m)+o*m
    return _pt(im,lambda c:(c.set_source_rgba(1,1,1,.07),c.move_to(sx+6,sy+2),c.line_to(sx+sw*.40,sy+2),c.line_to(sx+sw*.18,sy+sh-2),c.line_to(sx+6,sy+sh-2),c.close_path(),c.fill()),1)
def tvpic(w,h):
    """the same picture, cut to his screen: the thief, the bag, the lion"""
    q=lionpic(False,False).q; hh=int(1080*h/w); y1=1240; c=q[y1-hh:y1].copy(); z=1080/w; return _pt(c,lambda c_:(c_.rectangle(20*z,18*z,104*z,40*z),fill(c_,(.88,.12,.14)),c_.arc(39*z,38*z,6.5*z,0,7),fill(c_,(1,1,1)),c_.select_font_face("Lilita One"),c_.set_font_size(27*z),c_.move_to(53*z,47.5*z),c_.set_source_rgb(1,1,1),c_.show_text("LIVE")),1)
def n12(deg=0):
    """Dad; his board turns to OPEN; the next picture is film 1's first: the same room, the same table"""
    sys.path.insert(0,"/home/claude/ag/heist/club"); import club_kit as K_; from sheets import cell
    TX,TY,TW,TH=30,840,540,566; pic=tvpic(TW-52,TH-78); D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,880-D,1.86,deg)
    p=cell("dad16",1); x0,y0,x1,y1=b.box(p); im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496,z=1)
    im=K_.table(im,"front",.86); g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); im=K_.over(im,g_); im=tvset(im,pic,TX,TY,TW,TH)
    s=type("F",(),{})(); s.q=im; say(s,"We're open.",130,584,470,156,84,(642,1046),566); return s.q.clip(0,255).astype(np.uint8)
SH=[(n1,"0,0 s","„Who saw this?“","Šluosto pistoletą ir klausia viso namo. Vagis sėdi jam už nugaros."),
    (n2,"1,5 s","„Me.“","Vagis prisipažįsta ir pakelia ranką. Niekas neatsisuka."),
    (n3,"3,0 s","„No comment.“","Vale užsigesina pats. Apačioje tuščias tyrėjo fotelis."),
    (n4,"4,8 s","„I'm asleep.“","Lempa užgesinta, žaidimas ne."),
    (n5,"6,8 s","ŠŪVIS","Netyčia, į stulpą. Užgęsta žibintas ir visi tušti langai."),
    (n6,"8,4 s","PAM KAVA","Šūvis trūkteli jos puodelį. Kava išlekia pro šoninį langą."),
    (n7,"10,2 s","„Whose is this?“","Rado krepšį, vagies nemato. Vagis kelia abi rankas."),
    (n8,"12,4 s","„Ask him.“","Suzan užsidengia akis. „Him“ yra jos vyras Cain."),
    (n9,"14,2 s","„Not mine!“","Cain meluoja, perukas pašoka. Paskutinis šviečiantis langas."),
    (n10,"16,6 s","VISKAS TAMSU","Tyrėjas tiria savo paties skylę. Cain siekia savo krepšio."),
    (n11,"18,6 s","LIVE","Permirkęs lipdukas nukrinta. Po juo auksinis liūtas."),
    (n12,"21,0 s","„We're open.“","Televizoriuje tas pats vaizdas. Lentelė apsiverčia į OPEN.")]
def sheet(w=450,g_=16,top=96,cap=112):
    """Not_Mine_kadrai_v2.png from st/: six in a row, number, second, line"""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b_=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b_ else ""),s); h=w*16//9; n=len(SH); R_=(n+5)//6; S=Image.new("RGB",(g_+6*(w+g_),top+R_*(h+cap+g_)),"white"); d=ImageDraw.Draw(S); K_=(28,24,26)
    d.text((g_,24),"5 serija „Not Mine“, kadrai v2",font=F(40),fill=K_); d.text((S.width-g_,36),"12 kadrų, filmas apie 25 s",font=F(26,False),fill=(90,86,88),anchor="ra")
    for i,(_,s,l,t_) in enumerate(SH):
        x=g_+i%6*(w+g_); y=top+i//6*(h+cap+g_); d.text((x,y),"%d"%(i+1),font=F(30),fill=(196,30,38)); d.text((x+54,y+6),s,font=F(23,False),fill=(90,86,88)); d.text((x+w,y+5),l,font=F(24),fill=K_,anchor="ra"); L=[""]
        for q in t_.split():
            if d.textlength(L[-1]+" "+q,font=F(20,False))>w: L.append("")
            L[-1]=(L[-1]+" "+q).strip()
        assert len(L)<3,t_
        for j,q in enumerate(L): d.text((x,y+44+j*26),q,font=F(20,False),fill=K_)
        S.paste(Image.open(ME5+"st/%02d.png"%(i+1)).convert("RGB").resize((w,h),Image.LANCZOS),(x,y+cap-8))
    S.save(ME5+"Not_Mine_kadrai_v2.png"); print(S.size)
if __name__=="__main__":
    import resource,time
    for i,q in enumerate(SH,1):
        if str(i) in A5: t0=time.time(); cv2.imwrite(ME5+"st/%02d.png"%i,q[0]()); print(i,"%.1f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)
    if "lapas" in A5: sheet()
