"""Stage costumes for "Bug in My Sobriety". Face, head and proportions are the canon rigs', untouched.
sofia_dark_diva(): black one-shoulder gown, red lining, opera gloves, red heels, ponytail x1.2.
client_look(v): "wine" (the audit's) or "ivory"."""
import paths as PT
from base import *
import numpy as np
from kit import cut,ellipse
H=lambda s:tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
GOWN=H('#211B29');LINE=H('#B51F38');RIM=(.50,.37,.58);SHEEN=(.31,.24,.36);GLOVE=(.33,.20,.38);WINE=H('#682438');IVORY=H('#F5E9CF');GOLD=H('#D6A442')
WIND=[0.]
def _gown(k,bt,seed,badge):
    c=k.c;c.save();c.reset_clip();w=WIND[0];fl=1
    # bare shoulders and neck, over the rig's coat
    c.move_to(-37,bt+1);c.curve_to(-20,bt-6,20,bt-6,37,bt+1);c.line_to(40,bt+34);c.line_to(-40,bt+34);c.close_path();c.set_source_rgb(*sfs.SKIN);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke()
    # the lining: the skirt's back, blown to the right
    c.move_to(-20,bt+110);c.line_to(-66,fl);c.line_to(30,fl-6);c.curve_to(50,fl-10,66+w*30,fl-10-w*4,84+w*62,fl-w*30);c.curve_to(72+w*46,-70-w*16,50+w*10,bt+146,30,bt+100);c.close_path();c.set_source_rgb(*LINE);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke()
    c.set_source_rgba(.45,.04,.12,.8);c.set_line_width(1.8)
    for q in(.35,.7):c.move_to(26+q*6,bt+130);c.curve_to(34+q*12,-90,42+q*20+w*20,-50,40+q*30+w*36*q,fl-6);c.stroke()
    c.set_source_rgb(*sfs.SKIN);c.move_to(12,-150);c.line_to(29,-150);c.line_to(27,-10);c.line_to(17,-10);c.close_path();c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(1.8);c.stroke()
    # the gown's front with its slit
    c.move_to(-40,bt+30);c.curve_to(-22,bt+22,8,bt+14,20,bt-3);c.line_to(37,bt+1);c.curve_to(42,bt+30,38,bt+70,29.5,bt+94)
    c.curve_to(44,bt+116,46,bt+136,42,bt+150);c.curve_to(26,bt+172,8,-70,-6,fl)
    c.line_to(-79,fl);c.curve_to(-72,-30,-54,bt+176,-50,bt+158);c.curve_to(-48,bt+130,-44,bt+116,-29.5,bt+94);c.curve_to(-34,bt+74,-42,bt+60,-40,bt+30);c.close_path()
    c.set_source_rgb(*GOWN);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.4);c.stroke()
    c.set_source_rgb(*SHEEN);c.move_to(-34,bt+36);c.curve_to(-36,bt+62,-26,bt+84,-25,bt+96);c.curve_to(-40,bt+128,-46,bt+160,-58,fl-4);c.line_to(-44,fl-4);c.curve_to(-36,bt+165,-30,bt+128,-18,bt+96);c.curve_to(-19,bt+82,-27,bt+62,-24,bt+32);c.close_path();c.fill()
    c.set_source_rgb(*RIM);c.set_line_width(2.);c.set_line_cap(1)
    c.move_to(-36,bt+33);c.curve_to(-20,bt+25,10,bt+17,23,bt+2);c.stroke()
    for a,b in((-8,-26),(8,-12)):c.move_to(a,bt+106);c.curve_to(a+2,bt+150,b,-60,b-4,fl-6);c.stroke()
    c.move_to(-30,bt+94);c.curve_to(-10,bt+101,10,bt+101,30,bt+94);c.stroke()
    # one red heel out of the slit
    cut(k,[(14,-18),(29,-18),(45,-4),(45,1),(27,1),(21,-6),(18,-6),(17,2),(13,2)],(.90,.11,.20),shadow=False,lw=1.8)
    # one pendant
    c.set_source_rgb(*S2.sf.GOLD);c.set_line_width(1.5);c.move_to(-9,bt-3);c.curve_to(-6,bt+6,-3,bt+10,0,bt+12);c.move_to(9,bt-3);c.curve_to(6,bt+6,3,bt+10,0,bt+12);c.stroke()
    cut(k,[(0,bt+10),(6,bt+18),(0,bt+29),(-6,bt+18)],LINE,shadow=False,lw=1.5)
    c.restore()
def _arm(k,sx,sy,a1,a2,seed,ln=48,w=15):
    if not S2.STATE.get('costumed'):S2.STATE['costumed']=True;_gown(k,sfs.BODY_TOP,0,False)
    d=lambda a:(math.sin(math.radians(a)),math.cos(math.radians(a)))
    ex,ey=sx+d(a1)[0]*ln,sy+d(a1)[1]*ln;hx,hy=ex+d(a1+a2)[0]*ln,ey+d(a1+a2)[1]*ln
    gx,gy=sx+(ex-sx)*.5,sy+(ey-sy)*.5
    def bone(x0,y0,x1,y1,w0,w1,col):
        g=math.atan2(y1-y0,x1-x0);n=(-math.sin(g),math.cos(g))
        cut(k,[(x0+n[0]*w0/2,y0+n[1]*w0/2),(x1+n[0]*w1/2,y1+n[1]*w1/2),(x1-n[0]*w1/2,y1-n[1]*w1/2),(x0-n[0]*w0/2,y0-n[1]*w0/2)],col,shadow=False,lw=2)
        return n
    bone(sx,sy,ex,ey,w,w*.92,sfs.SKIN)
    bone(gx,gy,ex,ey,w*1.04,w*.94,GLOVE);n=bone(ex,ey,hx,hy,w*.92,w*.74,GLOVE)
    c=k.c;c.set_source_rgb(*RIM);c.set_line_width(1.8);c.set_line_cap(1)
    c.move_to(ex+n[0]*w*.24,ey+n[1]*w*.24);c.line_to(hx+n[0]*w*.18,hy+n[1]*w*.18);c.stroke()
    m=(-(ey-sy)/ln,(ex-sx)/ln);c.set_line_width(2.4);c.move_to(gx+m[0]*w*.5,gy+m[1]*w*.5);c.line_to(gx-m[0]*w*.5,gy-m[1]*w*.5);c.stroke()
    return hx,hy
def _gloved(name):                                                    # her approved painted hands, the skin and cuffs turned to glove satin
    key=('cut',name)
    from PIL import Image
    r=np.asarray(Image.open(os.path.join(S2.HANDS_CUT,name+'.png')).convert('RGBA')).astype(np.float32);al=r[...,3:]/255
    r[:1562,:,3]=0;al=r[...,3:]/255;a=np.zeros(r.shape,np.uint8);a[...,3]=r[...,3];a[...,:3]=(r[...,2::-1]*al)
    l=a[...,:3].astype(np.float32).mean(2,keepdims=True)/255/np.maximum(al,.01)
    lo,hi=np.array([.13,.08,.12]),np.array([.40,.215,.345])              # BGR: ink -> glove
    t=np.clip((l-.18)/.42,0,1);a[...,:3]=((lo*(1-t)+hi*t)*al*255).astype(np.uint8);buf=bytearray(a.tobytes());q=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4);return key,q
E0=S2.earring_s2
def _ear(k,x,y,lgx=0.,spark=0.,seed=0):
    c=k.c;c.save();c.translate(x,y);c.scale(1.35,1.35);c.translate(-x,-y);E0(k,x,y,lgx,spark,seed);c.restore()
def sofia(k,x,feet,s,P,lk,painted=None,wind=0.,lag=(0,0)):
    WIND[0]=wind;S2.HANDS_CUT=S2.HANDS_CUT
    o=(S2._costume,S2.arm_s2,sfs.ponytail,sfs._eye);keep=dict(S2._CACHE)
    def tail(k_,hy,gx,gy,sd):
        c=k_.c;c.save();c.translate(24,hy-60);c.rotate(-1.02*wind);c.scale(1.2,1.2);c.translate(-24,-(hy-60));o[2](k_,hy,gx,gy,sd);c.restore()
    def eye(k_,ex,ey,side,lid,pup,look,r,sd,cl):return o[3](k_,ex,ey,side,lid,pup,lk[0] if side<0 else lk[1],r,sd,cl)
    cut0=sfs.cut
    sfs.cut=lambda k_,p,col,*a,**kw:None if col==S2.CHARCOAL_DARK and len(p)==5 else cut0(k_,p,col,*a,**kw)      # the coat's roll collar
    S2._costume,S2.arm_s2,sfs.ponytail,sfs._eye=_gown,_arm,tail,eye;S2.earring_s2=_ear;SF.FACES[901]=P
    if painted:key,q=_gloved(painted);S2._CACHE[key]=q
    try:return S2.sofia(k,x,feet,s,'stand','b901',(0,0),lag,painted=painted,hands=('none','none'))
    finally:
        S2._costume,S2.arm_s2,sfs.ponytail,sfs._eye=o;sfs.cut=cut0;S2.earring_s2=E0;S2._CACHE.clear();S2._CACHE.update(keep)
def rose(c,x,y,r):
    c.save();c.translate(x,y);c.set_line_cap(1)
    c.move_to(r*.3,r*.6);c.curve_to(r*1.3,r*.7,r*1.5,r*1.5,r*1.2,r*1.9);c.curve_to(r*.5,r*1.7,r*.2,r*1.2,r*.3,r*.6);c.set_source_rgb(.25,.38,.22);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(1.8);c.stroke()
    c.new_path();c.arc(0,0,r,0,2*math.pi);c.set_source_rgb(.80,.10,.16);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2);c.stroke()
    c.set_line_width(1.6);c.arc(0,0,r*.55,-.4,3.6);c.stroke();c.arc(r*.1,-r*.05,r*.25,1.8,6);c.stroke();c.restore()
def _clean():                                                        # the approved cut had a green jacket and lilac paper left at its edge
    from PIL import Image
    p=os.path.join(BH.G,'client_hands_cut.png');r=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
    cold=((r[...,0]-r[...,2])<48)&(r[...,:3].mean(2)>58);r[cold,3]=0
    al=r[...,3:]/255;a=np.zeros(r.shape,np.uint8);a[...,3]=r[...,3];a[...,:3]=r[...,2::-1]*al
    BH._CUT[p]=cairo.ImageSurface.create_for_data(bytearray(a.tobytes()),cairo.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4)
HAIRWIND=[0.]
LOOK={'wine':(WINE,H('#4E1829'),IVORY,H('#4E1829')),'ivory':(IVORY,H('#D9C9A8'),(1.,.985,.95),(.13,.11,.15))}
def client(k,x,feet,s,v,face='plain',skew=((3.2,2.2),(-3.2,2.2)),look=(0,0)):
    J,JD,SH,LAP=LOOK[v];_clean();e0=co.ELBOW[0];co.ELBOW[0]=True
    keep=(co.LOOKS['B'],co.SHIRT,co.SHIRT_DARK,co.TROUSERS,co.TROUSERS_DARK,co.CORD,co.gear,co.cut,co.ellipse,co.NO_FOB[0],co.BOOT,co.BELT)
    f0=dict(co.FACES[face])
    try:
        co.LOOKS['B']=dict(keep[0],jacket=J,dark=JD,collar=LAP);co.SHIRT=SH;co.SHIRT_DARK=tuple(q*.72 for q in SH) 
        co.TROUSERS=(.14,.12,.15);co.TROUSERS_DARK=(.30,.26,.31);co.CORD=LAP;co.NO_FOB[0]=True;co.BOOT=(.10,.08,.09);co.BELT=(.10,.08,.09)
        co.gear=lambda k_,gx,gy,r,col=None,seed=0:rose(k_.c,gx+7,gy+17,16)
        def cut_(k_,pts,col,*a,**kw):
            if col==co.TROUSERS and len(pts)==4 and pts[2][1]==-12:                    # a slight flare
                m=(pts[2][0]+pts[3][0])/2;pts=[pts[0],pts[1]]+[(m+(p[0]-m)*1.22,-13) for p in pts[2:]]
            if col==LAP and len(pts)==5:                                                # a wide satin shawl lapel to the button
                o=1 if pts[0][0]>0 else -1;bt=co.BT;low=bt+(84 if o>0 else 112)
                pts=[(o*27,bt+14),(o*31,bt-12),(o*53,bt-15),(o*62,bt+34),(o*(38 if o>0 else 31),low),(o*(31 if o>0 else 26),low)]
                keep[7](k_,pts,col,*a,**kw);c=k_.c;c.set_source_rgb(.40,.36,.44);c.set_line_width(2.4);c.set_line_cap(1);c.move_to(o*47,bt-4);c.curve_to(o*53,bt+14,o*52,bt+32,o*40,bt+66);c.stroke();return
            return keep[7](k_,pts,col,*a,**kw)
        co.cut=cut_
        def el_(k_,x_,y_,*a,**kw):
            if len(a)>3 and a[2]==(0.90,0.90,0.88) and y_<co.BT+80:            # three buttons open
                bt=co.BT;keep[7](k_,[(0,bt+80),(-20,bt-2),(20,bt-2)],co.SKIN,shadow=False,lw=1.6)
                c=k_.c;c.set_source_rgb(*co.SKIN);c.rectangle(-17,bt-12,34,14);c.fill();c.set_source_rgba(*INK,.55);c.set_line_width(1.6);c.set_line_cap(1)
                
                for i,(hx,hy) in enumerate(((-9,24),(6,22),(-4,31),(9,31),(1,37),(-6,41),(5,45),(-1,51),(3,57))):
                    g=HAIRWIND[0];c.move_to(hx,bt+hy);c.curve_to(hx+2+g*5,bt+hy+3-g*3,hx+1+g*9,bt+hy+6-g*7,hx+3+g*16,bt+hy+7-g*(9+i%3*3));c.stroke()
                c.set_source_rgb(*INK);c.set_line_width(4.2);c.move_to(-17,bt+4);c.curve_to(-12,bt+22,-5,bt+27,0,bt+28);c.curve_to(5,bt+27,12,bt+22,17,bt+4);c.stroke()
                c.set_source_rgb(*GOLD);c.set_line_width(2.2);c.move_to(-17,bt+4);c.curve_to(-12,bt+22,-5,bt+27,0,bt+28);c.curve_to(5,bt+27,12,bt+22,17,bt+4);c.stroke();c.set_source_rgba(*INK,.7);c.set_line_width(1.8)
                for sx in(-1,1):keep[7](k_,[(sx*20,bt-10),(sx*40,bt-6),(sx*31,bt+20),(sx*9,bt+34)],SH,shadow=False,lw=1.8)
                return
            keep[8](k_,x_,y_,*a,**kw)
            if len(a)>2 and a[2]==co.BOOT and y_==-9:c=k_.c;c.set_source_rgb(.93,.90,.95);c.set_line_width(3);c.set_line_cap(1);c.move_to(x_-16,-7);c.curve_to(x_-8,-10,x_+4,-10,x_+12,-7);c.stroke()
        co.ellipse=el_;co.FACES[face].update(skew=skew)
        return co.client(k,x,feet,s,'stand',face,look,badge=False)
    finally:
        co.LOOKS['B'],co.SHIRT,co.SHIRT_DARK,co.TROUSERS,co.TROUSERS_DARK,co.CORD,co.gear,co.cut,co.ellipse,co.NO_FOB[0],co.BOOT,co.BELT=keep;co.ELBOW[0]=e0
        co.FACES[face].clear();co.FACES[face].update(f0)
if __name__=='__main__':
    BH.install();q,c,k=new(1900,1250,1);c.set_source_rgb(*H('#8b5a72'));c.paint()
    P=SF.FACES[303];z=((0,0),(0,0))
    sofia(k,240,1190,2.5,P,z,'W1_rest');sofia(k,700,1190,2.5,P,z,'W1_rest',wind=1.,lag=(3,-4))
    client(k,1330,1190,2.32,'ivory',skew=((0,0),(0,0)));HAIRWIND[0]=1.;client(k,1700,1190,2.32,'ivory',skew=((0,0),(0,0)))
    q.write_to_png(PT.W+'cos.png')
