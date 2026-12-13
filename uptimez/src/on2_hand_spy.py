"""Office Noir 2 v44: where hands are drawn (code spy), for on2_picture_pass's places to read. Not a check by itself:
the hands it does not see are found by reading the picture there. Lines that draw a hand as an ellipse: HAND_EL."""
import sys, math, inspect, collections, json
import on2_motion as m
import kit, hands_ps, noir2_cast as n, sofia_ob as so, hands_v6, client_ob
HAND_EL={'kit.py:287':'kit.arm BALL','acts_ob.py:108':'acts_ob.arm BALL','sofia_v4.py:72':'sofia rig BALL','sofia_v4.py:74':'sofia rig NAIL dot',
 'mom_on.py:357':'mom_on._hand ELLIPSE','mom_bc.py:154':'mom_bc._hand ELLIPSE','on2_board.py:217':'Shadow palm ELLIPSE','on2_board.py:220':'Shadow finger ELLIPSE',
 'on2_motion_b68.py:550':'Don thumb ELLIPSE','on2_motion_b68.py:554':'Don fist ELLIPSE','on2_motion_b68.py:560':'Don coupe-hand ELLIPSE','on2_motion_b68.py:586':'Pam broom-hand ELLIPSE'}
for ln in (145,155,159,162,169,234,308,380,1285,1471,1473,1538,1559,1571,1590,1593,1690,1802,1941,1950):
    HAND_EL['noir2_cast.py:%d'%ln]='noir2_cast:%d ELLIPSE'%ln
LOG=[]
def who(stack):
    for f in stack:
        fn=f.function; md=f.filename.split('/')[-1][:-3]
        if fn in ('star','star_back','party','runner','over_shoulder','insert'): return 'Sofia'
        if fn=='shadow' or fn=='arm_in': return 'Shadow'
        if md=='don_on' or fn in ('don_noir','detective'): return 'Detective'
        if md=='don_v4' or fn=='don': return 'Don'
        if md.startswith('client') or fn=='client': return 'Client'
        if fn=='rich_hand': return 'Rich hand'
        if md.startswith('pam') or fn=='pam': return 'Pam'
        if md.startswith('mom') or fn.startswith('mom'): return 'Mom'
        if md=='waiter_kit' or fn=='robot': return 'Robot'
        if fn in ('bartender','barman') or md=='bar_ob': return 'Bartender'
        if md=='sofia_ob' or md=='sofia_v4' or md=='sofia_ss': return 'Sofia'
    return '?'+'/'.join(f.function for f in stack[:3])
def rec(c, x, y, tag, stack, r=None):
    dx,dy=c.user_to_device(x,y)
    rr=abs(c.user_to_device_distance(r if r else 12,0)[0])
    LOG.append((round(dx,1),round(dy,1),tag,who(stack),rr))
od=hands_ps.draw
def draw(k,g,hx,hy,w,skin,d,arm):
    st=inspect.stack()[1:14]; rec(k.c,hx,hy,'hands_ps.draw "%s"%s'%(g,' glove' if (hands_ps.GLOVE[0] is not None and g in hands_ps.GLOVE_SHAPES) else ''),st,w*0.5)
    return od(k,g,hx,hy,w,skin,d,arm)
hands_ps.draw=draw
ow=hands_v6.wrap_palm
def wp(c,x,y,w,ang,skin,arm=1,part="all",handle=None):
    st=inspect.stack()[1:14]; rec(c,x,y,'canon wrap_palm %s'%part,st,w*0.5); return ow(c,x,y,w,ang,skin,arm,part,handle)
hands_v6.wrap_palm=wp
for nm in ('hand','_glove_finger'):
    of=getattr(n,nm)
    def mk(of,nm):
        def f(k,x,y,*a,**kw):
            st=inspect.stack()[1:14]; rec(k.c,x,y,'noir2.%s (old)'%nm,st); return of(k,x,y,*a,**kw)
        return f
    setattr(n,nm,mk(of,nm))
ofg=so._fingers
def fing(k,hx,hy,*a,**kw):
    st=inspect.stack()[1:14]; rec(k.c,hx,hy,'sofia_ob._fingers (old)',st); return ofg(k,hx,hy,*a,**kw)
so._fingers=fing
oc=client_ob.client
def cl(k,*a,**kw):
    o=oc(k,*a,**kw); st=inspect.stack()[1:14]
    if client_ob.CANON_HANDS[0]:              # v44: the rig's hands go through hands_ps (logged there), or the caller draws them
        return o
    for (x,y) in o["hands"]: rec(k.c,x,y,'client_ob rig hand (own)',[inspect.FrameInfo(None,'client_ob.py',0,'client',None,None)]+st,24)
    return o
client_ob.client=cl
for mod in list(sys.modules.values()):
    try:
        if getattr(mod,'client',None) is oc: mod.client=cl
    except Exception: pass
oel=kit.ellipse
def el(k,x,y,rx,ry,col,*a,**kw):
    f=inspect.stack()[1]; key=f.filename.split('/')[-1]+':'+str(f.lineno)
    if key in HAND_EL: rec(k.c,x,y,HAND_EL[key],inspect.stack()[1:14],max(rx,ry))
    return oel(k,x,y,rx,ry,col,*a,**kw)
for mod in list(sys.modules.values()):
    try:
        if getattr(mod,'ellipse',None) is oel: mod.ellipse=el
    except Exception: pass

_star = n.star
def star(k, x, feet, s=1.0, pose="g_stand", *a, **kw):
    o = _star(k, x, feet, s, pose, *a, **kw)
    if pose == "g_hide" and not n.V44[0]:                  # her glove over her mouth: drawn inline in star() (v43; v44 draws the canon palm)
        hx, hy = o["head"]
        rec(k.c, hx + 18 * s, hy + 33 * s, 'g_hide glove over the mouth (inline)', [inspect.FrameInfo(None, 'noir2_cast.py', 0, 'star', None, None)], 16 * s)
    return o
n.star = star
for mod in list(sys.modules.values()):
    try:
        if getattr(mod, 'star', None) is _star: mod.star = star
    except Exception: pass
