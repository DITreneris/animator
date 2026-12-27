"""draw every layer once, at 540x960, premultiplied float16"""
import paths as PT
import sys,inspect,kit3
from kit3 import *
C=PT.W+'cacheHD/'
def hf(l):return l
def sv(n,l):np.save(C+n,np.clip(l,0,1).astype(np.float16))
def job1():
    for i,o in enumerate((0,)):
        m=('line',7,0,0,0,0) if i==0 else('open',7.5 if i>1 else 7,o,0,0,0)
        for nm,lk in(('x',((1.0,.72),(-1.0,.72))),('f',((0,0),(0,0))),('r',((.75,-.2),(.75,-.2)))):
            P=dict(SING,mouth=m) if nm=='x' else dict(SIDE,brows=((-17,-17,1),(-17,-17,1)),mouth=m)
            a,al=sof(P,lk,0,(3,-4));r=rim(al,9)*al;a=a*(1-r*.55)+RIML*r*.55;sv(f's_{nm}{i}',hf(np.dstack([a,al])))
    a,al=sof(SIDE,((.80,.95),(-.80,.95)),0,(0,0));sv('solo',hf(np.dstack([a,al])))
    for n,b in dict(plum=plum(),plumd=plum(.85),plum6=plum(.62),dark=plum(1.,((300,(.30,.13,.33)),)),two=plum(1.,TWO,(270,470)),wide=plum(.85,((286,(.36,.10,.28)),(234,(.52,.15,.35)),(182,(.62,.21,.39))),(290,520))).items():sv('bg_'+n,hf(b))
    im=room(office((300,318,2.30))/.56,1328,(690,1010));im=shadow(im,700,1690,250,20);im=shadow(im,205,1830,150,18)
    q,c,k=surf();c.identity_matrix();c.set_line_join(1);c.set_line_cap(1);c.save();c.translate(935,1000);c.scale(.52,.52);PR.lamp(c,0,0,2.72,L=300,r0=95,r1=130);c.restore()
    for d in(-1,0,1):c.set_source_rgb(*PR.INKB);c.set_line_width(12);c.move_to(935,1340);c.line_to(935+d*70,1440);c.stroke()
    a,al=arr(q);im=im*(1-al)+a*np.array([.8,.7,.9],np.float32);sv('bg_office',hf(spot(im,im*1.35+SPOT*.07,(640,1110),215,src=(805,1068),k=.22)))
    src=inspect.getsource(still2).replace("    ppl=a*","    ro=room(bg,fl,(sh[0]-150,sh[1]+30))\n    for gx,gw in((T((CX+5,0))[0],66*u),(T((SX,0))[0],74*v)):ro=shadow(ro,gx,T((0,479))[1],gw,int(11*u))\n    ppl=a*",1).replace("np.array([.74,.68,.84]","np.array([.82,.74,.90]")
    j=src.index("    save(put_fly");src=src[:j]+"    print('NOSE',n,29*1.35*u);sv(NAME,hf(im))\n"
    g=dict(globals());g['NAME']='cl_smile';exec(src,g);g['still2']()
    g['NAME']='cl_cold';s2=src.replace("'lids':(0,0)","'lids':(.30,.30)").replace("'brows':((-25,-21,5),(-25,-21,5))","'brows':((-17,-17,1),(-17,-17,1))").replace("('grin',13,0,0,0,0)","('line',8,0,0,0,0)");assert s2!=src;exec(s2,g);g['still2']()
def job2():
    for t in range(6):
        kit3.TURN=t*2*math.pi/18;p,_=pam('right');sv(f'pr{t}',hf(shade(lay(p,.48,720,2576,185,1950),(.88,.82,.94))));sv(f'pb{t}',hf(cut(lay(p,.865,725,2576,480,1980))));p,_=pam('up');sv(f'pu{t}',hf(cut(lay(p,.50,725,2576,800,1960))))
    p,_=pam('base');sv('pbase',hf(cut(lay(p,.50,725,2576,800,1960))));p,_=pam('broken');sv('pbrk',hf(cut(lay(p,.95,725,1200,540,1330))))
    for n in DON:d,k=don(n);sv('don_'+n,d*np.array([.92,.88,.95,1],np.float32))
    for i in range(9):kit3.LA=.50+i*.37/8;sv(f'rob{i}',hf(shade(lay(robot(),.95,0,1500,-200,1920),(.86,.80,.94))))
    g=cv2.imread(V+'g3/019.png');sv('client',hf(lay(key(g,inner=2500),2.75,345,470,520,1010)))
def job3():
    for f in range(180,226):
        l=sof1(f);a=l[...,3:];r=rim(a,12)*a;sv(f'g1_{f}',hf(l));None
def job4():
    for f in range(130,172):sv(f'g2s_{f}',hf(shade(lay(vid(2,f),1.0,235,1150,640,1690),(.92,.86,.96))))
    for f in range(24,56):sv(f'g2b_{f}',hf(lay(vid(2,f+120),1.5,0,0,0,60)))
def job5():
    kit3.EXK=.08
    for f in range(48,76):sv(f'g1_{f}',hf(sof1(f)))
globals()['job'+sys.argv[1]]()
