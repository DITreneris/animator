import paths as PT
import inspect
from kit3 import *
import scene as SC
C=PT.W+'cacheHD/'
_c=SC.cut
SC.cut=lambda *a,**k:_c(*a,**dict(k,w=1080,hh=1920))
sv=lambda n,l:np.save(C+n,np.clip(l,0,1).astype(np.float16))
def shd(im,x,y,w,h=16):                                # 1080 coordinates on a 540 picture
    q=np.zeros((1920,1080),np.uint8);cv2.ellipse(q,(int(x),int(y)),(int(w),int(h)),0,0,360,255,-1,cv2.LINE_AA);return im*(1-(cv2.GaussianBlur(q,(0,0),4).astype(np.float32)/255)[...,None]*.45)
b=SC.grade(SC.cut(454),(.86,.84,.90));b=shd(shd(b,700,1690,250,20),205,1880,150,18);sv('n_office',b)
sv('n_stage',SC.grade(SC.cut(530,lamps=False),(.80,.74,.92)))
sv('n_robot',SC.grade(SC.cut(1290,120,1200,lamps=False),(.50,.46,.60),.75))
sv('n_wide',SC.grade(SC.cut(1235),(.74,.68,.80),.80))
sv('n_two',SC.grade(SC.cut(716,170,790,'clean'),(.94,.92,.96)))
sv('n_pam',SC.grade(SC.cut(265,60,1000),(.62,.58,.70),.8))
P_=SC.cut(937-224/1.1,530-430/1.1,960/1.1,'clean')
sv('n_plum',SC.grade(P_,(.84,.78,.90)));sv('n_dark',SC.grade(P_,(.62,.60,.74)));sv('n_plumd',SC.grade(P_,(.70,.66,.78)))
src=inspect.getsource(still2);i=src.index("    ppl=a*");src=src[:i]+"    print('FLOOR',fl,'FEET',T((0,479))[1],u)\n    n_=cv2.resize(SCN(fl,T((0,479))[1]),(1080,1920),interpolation=cv2.INTER_CUBIC);ro=n_\n    for gx,gw in((T((CX+5,0))[0],66*u),(T((SX,0))[0],74*v)):ro=shadow(ro,gx,T((0,479))[1],gw,int(11*u))\n"+src[i:]
src=src.replace("np.array([.74,.68,.84]","np.array([.90,.84,.96]")
j=src.index("    save(put_fly");src=src[:j]+"    sv(NAME,im.astype(np.float32))\n"
def SCN(fl,feet):                                      # the wall meets the floor where the people's room has it
    z=(feet-fl)/(1210-925.);h=1920/z;y0=925-fl/z;print('cut',h,y0);h=min(h,1449);y0=min(max(0,y0),1449-h);return SC.grade(SC.cut(150,y0,h),(.80,.74,.86))
g=dict(globals());g['NAME']='nl_smile';exec(src,g);g['still2']()
g['NAME']='nl_cold';exec(src.replace("'lids':(0,0)","'lids':(.30,.30)").replace("'brows':((-25,-21,5),(-25,-21,5))","'brows':((-17,-17,1),(-17,-17,1))").replace("('grin',13,0,0,0,0)","('line',8,0,0,0,0)"),g);g['still2']()
