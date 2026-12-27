import paths as PT
import sys;sys.argv=['x']
import kit3
from board4 import *
C=PT.W+'cacheHD/';sv=lambda n,l:np.save(C+n,np.clip(l,0,1).astype(np.float16))
def lift(l,d):o=np.empty_like(l);o[:-d]=l[d:];o[-d:]=l[-3:-2];return o
for i,la in enumerate((.70,.87,1.0)):kit3.LA=la;sv(f'bandup_rob{i}',lay(robot(),1.05,560,800,430,1320))
U=230
def rays(c):
    c.set_source_rgb(1,.97,.88);c.paint();c.translate(650,1010-U);r=random.Random(4)
    for i in range(44):g=i*2*math.pi/44+r.uniform(-.04,.04);w=r.uniform(.018,.05);i0=r.uniform(400,560);c.move_to(i0*math.cos(g),i0*math.sin(g));c.line_to(1900*math.cos(g-w),1900*math.sin(g-w));c.line_to(1900*math.cos(g+w),1900*math.sin(g+w));c.close_path();c.set_source_rgb(*H('#35142F'));c.fill()
im=draw(np.zeros((1920,1080,3),np.float32),rays);d,k=don('hit');s=.66;a=math.radians(12);R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s;o_=np.array([300,2060])-R@np.array([720,2576]);T=R@np.array([745,800])+o_
im=over(im,cv2.warpAffine(d[:2566],np.float32(np.c_[R,o_-np.array([0,U])]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE));im=over(im,lift(lay(pam('base')[0],.56,725,2576,810,2060),U));T=T-np.array([0,U])
im=draw(im,lambda c:(c.translate(0,-U),c.save(),c.translate(820,860),c.rotate(.35),c.scale(.62,.62),PR.fan(c,0,0,225,318,-350,(-240,-110,60,190)),c.restore(),[(c.save(),c.translate(620+i*66,1080-abs(i-2)*40),c.rotate(i*1.3),PR.poly(c,[(-26,-14),(24,-10),(5,24)]),PR.fs(c,'#8D86A6',7),c.restore()) for i in range(5)]))
im=draw(im,lambda c:(PR.poly(c,[(T[0]+30+(170 if j%2==0 else 78)*math.cos(j*math.pi/8),T[1]-10+(170 if j%2==0 else 78)*math.sin(j*math.pi/8)) for j in range(16)]),PR.fs(c,'#FFD25A',12)))
sv('freezeup',flyat(im,190,440,190,'bored',v='side',air=1))
