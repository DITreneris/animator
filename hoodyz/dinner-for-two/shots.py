"""Camera tests on the original 1080 x 1920 stage. Deliberately sparse acting keys."""
import csv,math
from pathlib import Path
from layout import *
from poses import ROW,ROOT,CHIP_FALL,CHIP_LAND
with (ROOT/'assets/review-frames.csv').open(encoding='utf-8',newline='') as fh:
    CHAPTERS={r['section']:tuple(int(r[k]) for k in ('first','middle','last')) for r in csv.DictReader(fh)}
CORE=tuple(k for group in CHAPTERS.values() for k in group)
CHIP=(CHIP_FALL-1,CHIP_FALL,(CHIP_FALL+CHIP_LAND)//2,CHIP_LAND)
EXTRA=(4,11,15,58,112,118,120,124,128,184,236,273,286,294,300,318,338,339,348,355,356,360,368,395,406,415,430,444,470,471,474)+CHIP+(488,)
SAMPLES=sorted(set(CORE)|set(EXTRA))
REPEAT=(11,15,71,184,200,236,257,258,273,286,293,294,406,415,444,470,471,474)+CHIP+(488,)
# x, y and magnification of source on the master. Never reposition the island.
CAM={'W':(0,0,1.0),'M':(58,118,1.225),'I':(328,335,1.74),'R':(0,210,1.717)}
INSERT=(99,900,2.78)
def camera(f):
    if f==120:return 'I',CAM['I']
    if f==128:return 'M',CAM['M']
    if 120<f<128:
        # Interpolate centre and view width in world units. No cut at 120.
        x0,y0,z0=CAM['I'];x1,y1,z1=CAM['M'];t=ease((f-120)/8)
        return ('I → M',
                (mix(x0,x1,t),mix(y0,y1,t),1/mix(1/z0,1/z1,t)))
    key='W' if f<48 or 144<=f<330 or f>=375 else 'M' if f<96 or 128<f<144 else 'I' if f<120 else 'R'
    return key,CAM[key]
def screen(cam,xy):
    a,b,z=cam
    return ((xy[0]-a)*z,(xy[1]-b)*z)
def data(f,model):
    p=seed(f,model);p['block']='origin'
    return p
def timed(p,f):
    p.update(frame=f,row=ROW[f]);return p
def start(f):
    if 11<=f<=16:return first(f)
    if f<11:
        p=timed(first(11),f);p.update(h=(190,664,-4),turn=-.28,look=(-7,-6),mode='open')
        arm(p,'H.R',(61,975),(78,856),(96,843))
        arm(p,'A.L',(645,1034),(610,1114))
        p.update(block='two',tong_origin=(311,871),tong_angle=-54)
        arm(p,'H.L',(301,973),p['tong_origin'],(259,840))
        return p
    if f<40:
        p=timed(first(16),f);p.update(block='self',mode='focus',turn=-.22,look=(-10,10),
                        h=(176,670,-4),e=(838,651,-3),eexpr='notices',tong_angle=-4)
        p['tong_origin']=(404,883)
        hand=fromlocal(p['tong_origin'],p['tong_angle'],(0,76))
        arm(p,'A.L',(503,1015),hand)
        arm(p,'H.R',(70,966),(152,865),(87,836))
        arm(p,'H.L',(307,970),(280,1051),(248,847))
        return p
    p=data(f,58);u=ease((f-47)/11)
    p.update(block='lift',mode='focus' if f<48 else 'happy',look=(-4,10),hexpr='pleased',eexpr='notices',
             h=between((172,666,6),P.HEAD_H[58],u),e=between((835,697,-5),P.HEAD_E[58],u),
             tong_angle=mix(54,39,u))
    arm(p,'A.L',between((550,913),(562,1064),u),between((449,888),(462,1072),u))
    return p
def prep(f):
    p=data(f,73);p.update(block='prep',hexpr='content',h=(168,659,-5),eexpr='notices',
               mode='focus',turn=.27,look=(9,10))
    arm(p,'H.R',(54,997),(102,921))
    arm(p,'H.L',(308,984),(246,930))
    arm(p,'A.R',(338,1078),(396,1140))
    if f<=96:
        arm(p,'A.L',(683,981),(611,915 if f==95 else 898));p['tong_angle']=-14
    elif f<=128:
        u=ease((f-112)/16)
        p.update(tong_angle=mix(-11,21,u))
        arm(p,'A.L',between((679,1055),(665,1017),u),between((666,1121),(587,960),u))
        if f>=118:p.update(eexpr='impressed',mode='happy')
        if f>=120:p.update(h=(169,663,-3))
    else:
        p.update(hexpr='fury' if f<=143 else 'yell',h=(177,681,-6),eexpr='impressed',
                 mode='open',look=(-2,0),turn=-.23,tong_angle=27)
        arm(p,'H.R',(55,961),(88,835))
        arm(p,'H.L',(327,934),(303,823))
        arm(p,'A.L',(652,1052),(558,982))
    return p
def answer(f):
    p=data(f,294);p.update(block='pair',mode='open',turn=.58,look=(6,-7),
                    eexpr='notices' if f<=308 else 'evacalm')
    if f<305:
        arm(p,'E.R',(879,1014),(872,1080))
    else:
        p['j']['E.R']=deepcopy(P.RIG[368]['E.R'])
        arm(p,'E.R',(684,1027),(680,1081 if f>=318 else 1124))
        p['j']['E.L']=deepcopy(P.RIG[368]['E.L'])
    return p
def change(f):
    if f==330:
        return timed(answer(329),330)
    p=data(f,368);p.update(block='reaction',mode='open',look=(6,-7),turn=.55,eexpr='evacalm')
    p['a']=P.HEAD_A[294];p['j']['A.R']=P.RIG[294]['A.R'];p['j']['A.L']=P.RIG[294]['A.L']
    p['h']=(176,656,-3) if f<349 else (176,666,3)
    p['hip']=(171,1127) if f<349 else (161,1129)
    if f<=355:
        p.update(hexpr='blind' if f<339 else 'reveal' if f<=348 else 'settle' if f<355 else 'deadpan',
                 gain=float(ROW[f]['eye_scale_pct'])/100,gaze=4 if f<342 else 14 if f<349 else 0)
        edge=603 if f<=338 else 749 if f==339 else 764 if f<=348 else 819 if f<355 else 839
        p['hem_y']=edge
        for sign,key in [(-1,'H.R'),(1,'H.L')]:
            sh=P.RIG[294][key][0];palm=(176+sign*116,edge+27)
            elbow=(176+sign*132,max(737,edge+95))
            arm(p,key,elbow,palm,sh)
        arm(p,'E.R',(684,1027),(680,1081))
    elif f<368:
        p['block']='fold'
        arm(p,'H.L',(265,963),(98,936))
        arm(p,'H.R',(64,948),(181,888))
    else:
        p.update(block='waiter',hexpr='deadpan',h=P.HEAD_H[368],a=P.HEAD_A[368])
        p['j']=deepcopy(P.RIG[368])
        if f>=375:arm(p,'A.R',(232,1157),(299,1138))
    return p
def finish(f):
    if f<405:
        p=timed(service(405),f)
        p.update(block='summon',mode='open',turn=.54,look=(9,-5))
        arm(p,'H.L',(265,976),(227,1014))
        arm(p,'H.R',(62,991),(81,1083))
        return p
    if f<417 or f>=435:return service(f)
    p=service(f);p.update(ram_angle=-62,ram_offset=(4,68),gr_angle=-44,gr_offset=(0,7))
    arm(p,'H.R',(69,1018),(111,1142))
    return p
def pose(f):
    if f<=63:return start(f)
    if 70<=f<=76:return shared(f)
    if 95<=f<=144:return prep(f)
    if 183<=f<=208:return impact(f)
    if 227<=f<=236:return untuck(f)
    if 257<=f<=294:return place(f)
    if 295<=f<=329:return answer(f)
    if 330<=f<=378:return change(f)
    if f>=393:return finish(f)
    raise ValueError(f'No static pose allocated for F{f:03d}')
def voice_pose(f):
    # The graphic plan has more timing samples than the static storyboard.
    # Head anchors in between the drawn poses are layout estimates only.
    if 145<=f<=179:
        p=timed(prep(144),f)
        p['h']=between(p['h'],(159,778,23),ease((f-145)/30))
        return p
    if ROW[f]['bubble']:return pose(f)
    return None
def reach():
    errors=[]
    for f in SAMPLES:
        for actor,chain in pose(f)['j'].items():
            for n,lim in enumerate(P.LENGTHS[actor[0]]):
                err=dist(chain[n],chain[n+1])-lim
                if err>.01:errors.append((f,actor,n,round(err,2)))
    return errors
if __name__=='__main__':print(len(SAMPLES),reach())

