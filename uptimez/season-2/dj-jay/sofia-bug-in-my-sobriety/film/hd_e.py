"""the 14:30 audit: new layers. a) her head turn moved right, b) the Client and Sofía in six steps, his hand in the pocket"""
import inspect
import hd_c
from hd_c import *
def ez(x):x=min(1,max(0,x));return x*x*(3-2*x)
import kit3
kit3.EXK=0.
import sys
for f in (range(44,84) if len(sys.argv)<2 else ()):
    dx=88*ez((f-50)/4)*(1-ez((f-64)/5));l=lay(kit3.key(cv2.imread(V+f'g1/{f+1:03d}.png'),inner=18),1.755,205/540*720,498/960*1280,398+dx,880);sv(f'g1_{f}',l)
def pocket(c):                                         # Gemini's hand stays; the trousers simply cover its fingers
    c.save();c.identity_matrix();c.set_line_join(1);c.set_line_cap(1)
    c.new_path();[c.line_to(*p) for p in((361,1213),(404,1206),(407,1219),(452,1240),(501,1250),(505,1318),(367,1318),(361,1262))];c.close_path();c.set_source_rgb(.14,.12,.15);c.fill()
    c.set_source_rgb(.10,.075,.07);c.set_line_width(5);c.move_to(362,1212);c.line_to(361,1262);c.line_to(367,1318);c.stroke()
    c.set_line_width(6);c.move_to(402,1216);c.curve_to(430,1232,470,1246,502,1250);c.stroke()
    c.set_source_rgb(.36,.31,.40);c.set_line_width(3);c.move_to(404,1227);c.curve_to(430,1243,470,1257,499,1261);c.stroke()
    c.set_line_width(3);c.move_to(402,1272);c.curve_to(418,1302,462,1310,488,1290);c.stroke();c.restore()
src2=src.replace("    R['c']=client(k,CX,478,.52,'ivory')","    R['c']=client(k,CX,478,.52,'ivory',skew=SKW);chest(c);pocket(c)")
i=src2.index("    P={'lids'");j=src2.index("    R['s']=");src2=src2[:i]+"    P=SFP\n"+src2[j:]
SM=({'lids':(.30,.30),'brows':((-17,-17,1),(-17,-17,1)),'mouth':('line',8,0,0,0,0)},{'lids':(.36,.36),'brows':((-14,-19,2),(-14,-19,2)),'mouth':('smile',10,2.2,0,3.5,0)},{'lids':(.36,.30),'brows':((-11.5,-22,3),(-13,-25,4)),'mouth':('smile',14,5.5,2.5,7.5,0)})
g=dict(globals())
def chest(c):                                          # the approved five hairs here too
    W=lambda X,Y:((X-270)/5.676+260.44,(Y-480)/5.676+305.76)
    c.new_path();[c.line_to(*W(*p)) for p in((229,603),(243,601),(262,607),(280,600),(287,610),(262,741),(259,741),(231,612))];c.close_path();c.set_source_rgb(*costume_skin);c.fill()
    c.new_path();[c.line_to(*W(*p)) for p in((291,616),(303,616),(296,735),(263,747))];c.close_path();c.set_source_rgb(1.,.985,.95);c.fill()
    c.set_source_rgb(*PR.INKB);c.set_line_width(.62);c.set_line_cap(1)
    for a_,b_ in(((226.5,604),(260.5,748)),((290,612),(260.5,748))):c.move_to(*W(*a_));c.line_to(*W(*b_));c.stroke()
    c.set_source_rgb(.60,.47,.39);c.set_line_width(.42)
    for x,y,d in((249,626,1),(270,628,-1),(256,650,-1),(272,652,1),(262,676,1)):c.move_to(*W(x,y));c.curve_to(*W(x+d*2,y+5),*W(x+d*4,y+8),*W(x+d*4.4,y+13));c.stroke()
from costume import co as _co
costume_skin=_co.SKIN
g.update(chest=chest,costume_skin=costume_skin)
def main_wide():
  for n,(k_,m) in enumerate(((0,0),(.35,0),(.7,0),(1.1,0),(1.1,1),(1.1,2))):
        g.update(NAME=f'cl{n}',SKW=((3.2*k_,2.2*k_),(-3.2*k_,2.2*k_)),SFP=dict(SM[m],pupil=5.4,look=(0,0),closed=None));exec(src2,g);g['still2']()
def main_close():                                      # his face from close: the camera of the same room, 2.2 times nearer
    z=2.58*3.1;hx=298.5+(343.6/2-270)/2.58;hy=331+(747.2/2-480)/2.58;s3=src2.replace("x0,y0,z=298.5,331,2.58",f"x0,y0,z={hx},{hy+4},{z}").replace("pocket(c)","pass").replace("rad=214*.55*1.03","rad=350")
    i=s3.index("    sv(NAME");s3=s3[:i]+"    print('NOSE',n,u)\n"+s3[i:]
    G_=dict(g);G_['SCN']=lambda a,b:SC.grade(SC.cut(265,340,422),(.80,.74,.86))
    for n,k_ in enumerate((0,.3,.6,.85,1.15)):G_.update(NAME=f'cc{n}',SKW=((3.2*k_,2.2*k_),(-3.2*k_,2.2*k_)),SFP=dict(SM[0],pupil=5.4,look=(0,0),closed=None));exec(s3,G_);G_['still2']()
import sys
if len(sys.argv)<2:main_wide()
main_close()
