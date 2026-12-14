"""F-numbered master controls for the eleven G3.S3 transfer windows."""
from copy import deepcopy
from math import sin,cos,pi,radians,dist,hypot
import poses as P
import stage as S
from actors import fromlocal
CENTRES=(12,15,71,75,184,228,258,286,406,415,P.CHIP_LAND)
CORE=tuple(n+i for n in CENTRES for i in (-1,0,1))
ALL=tuple(sorted(P.ROW))
RANGES=((11,16),(70,76),(183,208),(227,236),(257,294),(405,416),(444,450),(470,488))
def mix(a,b,t):return a+(b-a)*t
def between(a,b,t):return tuple(mix(x,y,t) for x,y in zip(a,b))
def sat(t):return min(1,max(0,t))
def ease(t):t=sat(t);return t*t*(3-2*t)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(t):return cos(radians(t)),sin(radians(t))
def offset(p,t,d):return plus(p,tuple(k*d for k in unit(t)))
def arm(p,name,elbow,hand,shoulder=None):
    if shoulder is None: shoulder=p['j'][name][0]
    p['j'][name]=[shoulder,elbow,hand]
def seed(f,b):
    return dict(frame=f,f=b,row=P.ROW[f],h=P.HEAD_H[b],e=P.HEAD_E[b],a=P.HEAD_A[b],hip=P.HIPS_H[b],
                j=deepcopy(P.RIG[b]),contacts=[],props={},owners={})
def first(f):
    p=seed(f,58);u=f-11
    p.update(h=(172,667,-3),e=(838,642,-3),mode='happy',turn=-.22,look=(-7,4),hexpr='hopeful',eexpr='notices')
    arm(p,'E.R',(688,986),(768,1124),(747,821))
    arm(p,'E.L',(975,982),(962,1134),(925,819))
    arm(p,'H.R',(61,941),(175,829),(80,834))
    arm(p,'A.R',(334,1067),(337,1162))

    origin=[(318,891),(319,891),(320,891),(321,891),(337,900),(361,909)][u]
    ang=[-61,-60,-59,-58,-55,-52][u]
    # The hinge and the robot grip are 76 master pixels apart on the same pair of tongs.
    ai=fromlocal(origin,ang,(0,76))
    hh=origin if f<=14 else [(257,871),(233,868)][f-15]
    ah=ai if f>=12 else (380,1001)
    p.update(tong_origin=origin,tong_angle=ang,tong_robot=ai)
    arm(p,'H.L',(297 if f<=14 else 281,968),hh,(243,834))
    arm(p,'A.L',(491,996) if f==11 else (494,975),ah,(596,977))
    return p
def shared(f):
    p=seed(f,73)
    l,r={70:((234,889),(362,851)),71:((232,893),(358,854)),72:((231,894),(356,855)),
         73:((230,895),(354,856)),74:((227,897),(350,858)),75:((220,897),(333,867)),76:((210,901),(314,875))}[f]
    p['corners']=l,r
    p['cloth_grips']=(['H.R'] if f>=71 else [])+(['A.R'] if f<=74 else [])
    arm(p,'H.R',(86,968),l if f>=71 else (153,906))
    arm(p,'A.R',(431,925) if f<=74 else (470,973),r if f<=74 else ((412,907) if f==75 else (451,914)))
    if f>=75:arm(p,'H.L',(308,990),(286,1045 if f==75 else 1009))
    return p
def impact(f):
    p=seed(f,184)
    if f==183:
        p['h']=(160,779,22)
        arm(p,'A.R',(365,873),(366,766))
        arm(p,'H.L',(221,1051),(282,932))
    if f>=186:
        t=(f-185)*pi/4
        arm(p,'H.R',(67,1000),(152+26*sin(t),916+33*cos(t)))
        arm(p,'H.L',(211,1044),(282-27*sin(t),922-34*cos(t)))
        p['eexpr']='notices'
    if f==208:
        arm(p,'A.R',(386,882),(397,779))
    # Cap points down at each release. The shaker changes hands zero times.
    keys={183:14,185:14,187:90,189:172,193:143,195:132,197:174,200:148,203:166,205:150,208:123}
    p['shake']=next(mix(keys[a],keys[b],(f-a)/(b-a)) for a,b in zip(keys,list(keys)[1:]) if a<=f<=b)
    u=ease((f-185)/4)
    if f>185:arm(p,'A.L',(631,1041),between((680,936),(651,962),u))
    return p
def untuck(f):
    p=seed(f,236)
    if f==236:return p
    u=ease((f-227)/9)
    p.update(h=between((184,728,-5),P.HEAD_H[236],u),e=between((835,683,0),P.HEAD_E[236],u),
             hip=between((158,1141),P.HIPS_H[236],u),hexpr='sheepish' if f<230 else 'shock',
             eexpr='notices' if f<232 else 'impressed')
    arm(p,'H.R',between((48,981),(54,957),u),between((116,985),(58,809),u),between((87,881),(104,853),u))
    arm(p,'H.L',between((278,1011),(358,956),u),between((366,976),(385,851),u),between((273,889),(309,826),u))
    grip={227:(322,924),228:(331,901),229:(339,871),230:(342,837),231:(350,794),
          232:(377,832),233:(360,805),234:(336,794),235:(317,799)}[f]
    arm(p,'A.R',between((387,1000),(346,897),ease((f-227)/4)),grip)
    arm(p,'E.R',(802,1001),between((871,981),(869,1016),u),(787,886))
    p['loose_corner']={227:(177,844),228:(241,833),229:(254,805),230:(246,772),231:(224,739),
                       232:(197,698),233:(164,658),234:(120,621),235:(78,592)}[f]
    return p
def place(f):
    p=seed(f,294)
    if f==294:return p
    flight=sat((f-286)/8)
    t=ease(flight);z=float(p['row']['hop_height_px']);compression=17*ease((f-279)/6)*(1-ease((f-285)/2))
    p.update(jump=t,lift=z,crouch=compression,mode='open' if f<280 else 'focus',
             turn=mix(-.29,.58,t),look=between((-10,9),(6,-7),t),eexpr='evacalm')
    p['a']=plus(between((494,804),(385,894),t),(0,compression-z))
    for k in ['A.R','A.L']:
        p['j'][k]=[plus(between(a,b,t),(0,compression-z)) for a,b in zip(P.RIG[236][k],P.RIG[294][k])]
    arm(p,'A.R',between((345,1056+compression-z),(187,1144-z),t),
        between((352,1148+compression-z),(244,1206-z),t))
    arm(p,'A.L',between((647,1040+compression-z),(558,1095-z),t),
        between((649,1140+compression-z),(596,1186-z),t))
    p['h']=(176,656,-3)
    # Right-hand contact on an ellipse. Her fingertip follows a material point during push and brake.
    theta=float(p['row']['tray_deg'])
    beta=theta if f<=265 else (theta-153 if f>=280 else 0)
    if f==257:beta=0
    target=(540+286*cos(radians(beta)),1240+286*.56*sin(radians(beta)))
    free={257:23,266:26,267:40,278:32,279:17,287:25,288:48}
    dx=free.get(f,48 if 266<f<280 or f>287 else 0)
    gapY= -min(70,dx*.8) if dx else 0
    tip=plus(target,(dx,gapY))
    if 266<=f<=279:
        tip=(826+dx,1240+mix(47,-9,ease((f-266)/13)))
    if f>=287:tip=between((820,1303),(882,1240),ease((f-287)/2))
    hand=plus(tip,(71,-30))
    start=(812,906)
    elbow=(895,1074)
    if f>=285:elbow=(887,1075)
    if f>=287:elbow=(897,1063)
    if f>=288:
        u=ease((f-287)/7)
        hand=between((891,1273),(852,1011),u)
        elbow=between((897,1063),(890,952),u)
        start=between((812,899),(799,873),u)
    if f>=263 and (f<=266 or f>=280):
        start=(814,927);elbow=(884,1100)
        if f>=288:
            start=between(start,(799,873),u);elbow=between(elbow,(890,952),u)
    if 287<=f<=292:hand=plus(hand,({287:19,288:32,289:23,290:39,291:31,292:16}[f],0))
    arm(p,'E.R',elbow,hand,start)
    p.update(rim=target,tip=plus(hand,(-71,30)),touch=258<=f<=265 or 280<=f<=286)
    return p
def service(f):
    p=seed(f,444)
    if f<444:p.update(eexpr='evacalm',look=(6,-6))
    if f>=470:p.update(eexpr='evacalm',mode='open',look=(7,-6))
    # The grater handle first closes at the rest point. The RAM short-edge grip is registered to its top.
    if f<=416:
        a=ease((f-406)/7)
        g=between(S.A['grater'],(254,1078),a)
        if f==407:g=(242,1104)
        hand=g if f>=406 else (245,1020)
        arm(p,'H.L',(246,971),hand)
        ang=mix(19,-44,a);off=(0,7*a)
        station=(4,68)
        rt=minus(S.A['ram'],fromlocal((0,0),17,station))
        v=ease((f-407)/7)
        rh=between((72,965),(91,1031),v)
        if f==415:rh=rt
        if f==416:rh=plus(rt,(-7,-16))
        arm(p,'H.R',(55,971),rh)
        p.update(gr_angle=ang,gr_offset=off,ram_angle=17 if f<=415 else 13,ram_offset=station,ram_at_rest=rt)
    else:
        p.update(gr_angle=-44,gr_offset=(0,7),ram_angle=-85,ram_offset=(4,68))
        u=float(p['row']['RAM_slide_pct'])/100-.70845
        # F450 lifts the stick off the teeth for the reset.
        arm(p,'H.R',(68,1025),(135+32*u,1143+28*u))
        if f==450:
            p['ram_angle']=-69
            arm(p,'H.R',(64,1015),(117,1150))
    return p
def state(f):
    return (first if f<=16 else shared if f<=76 else impact if f<=208 else untuck if f<=236 else place if f<=294 else service)(f)
def problems():
    errors=[]
    for f in ALL:
        p=state(f)
        for k,(a,b,c) in p['j'].items():
            for i,d in enumerate([dist(a,b),dist(b,c)]):
                if d>P.LENGTHS[k[0]][i]+.001:errors.append((f,k,i,round(d-P.LENGTHS[k[0]][i],1)))
    return errors
if __name__=='__main__':print(len(ALL),problems())

