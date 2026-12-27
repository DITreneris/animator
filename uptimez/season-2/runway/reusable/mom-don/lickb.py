"""Mom wets her thumb: Tomas's picture b in layers (hand, tongue) over picture a (the same head, no hand). Canvas 1430x1425 = 1080-picture x 543.75..1080, y 712.5..1247."""
import cv2,os,math,numpy as np
OX,OY,K=580/1152*1080,760/1152*1080,1430/(572/1152*1080)
_c={}
def src(n): z=1449/1152; return cv2.resize(cv2.imread(os.path.dirname(os.path.abspath(__file__))+"/gemini/"+n)[int(760*z):int(1330*z),int(580*z):int(1152*z)],(1430,1425),interpolation=cv2.INTER_CUBIC)
def build(wall):
    a,b=src("a.jpg"),src("b.jpg"); H,W=a.shape[:2]
    pl=lambda *p:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(p)],1)
    soft=lambda m,s=1.1:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
    # the hand: skin and sleeve with their own ink
    ink=(b.max(2)<105).astype(np.uint8); n,l,_,_=cv2.connectedComponentsWithStats(1-ink,connectivity=4)
    Z=pl((520,745),(560,700),(600,703),(640,745),(645,868),(700,858),(790,880),(808,930),(800,1130),(740,1165),(615,1185),(615,1225),(420,1425),(0,1425),(0,1395),(385,1015),(430,1040),(462,985))
    m=np.zeros((H,W),np.uint8)
    for x,y in((620,1000),(400,1200),(575,765),(590,850)): m|=(l==l[y,x]).astype(np.uint8)
    m&=Z; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m|=cv2.dilate(m,cv2.getStructuringElement(2,(35,35)))&ink&Z; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))&Z
    hand=np.dstack([b.astype(np.float32),soft(cv2.erode(m,np.ones((3,3),np.uint8)))])
    # the plate: her head of picture b, chin and lapels of picture a, no mouth
    up=soft(pl((0,0),(1430,0),(1430,600),(0,600)),6); plate=a*(1-up)+b*up; clean=plate.copy(); sk=np.median(a[770:850,480:760].reshape(-1,3),0); mz=soft(pl((560,640),(820,625),(820,760),(560,760)),5); clean=clean*(1-mz)+sk*mz
    # the open mouth with the tongue whole: where the thumb stood its left edge is drawn on
    q=b.copy(); th=pl((520,705),(600,705),(640,745),(645,900),(520,900)); q[th>0]=sk; pink=np.median(b[745:785,655:690].reshape(-1,3),0)
    q=cv2.fillPoly(q,[np.int32([(604,696),(592,740),(598,782),(625,808),(645,813),(660,760),(650,700)])],pink.tolist(),cv2.LINE_AA)
    q=cv2.fillPoly(q,[np.int32([(573,690),(598,690),(596,742),(584,734),(575,716)])],np.median(b[640:652,660:740].reshape(-1,3),0).tolist(),cv2.LINE_AA)
    cv2.polylines(q,[np.int32([(610,688),(597,697),(591,735),(594,772),(607,800),(628,815),(650,818)])],False,(22,18,26),14,cv2.LINE_AA)
    mm=pl((566,690),(590,640),(700,620),(800,640),(832,690),(805,745),(752,752),(712,820),(650,836),(600,822),(578,780),(580,715)); d=np.abs(q.astype(np.float32)-sk).max(2)>26; d=cv2.morphologyEx((d&(mm>0)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    mouth=np.dstack([q.astype(np.float32),soft(cv2.dilate(d,np.ones((3,3),np.uint8)))])
    if wall is not None:                                         # the archive clip hangs on the season 1 wall, not in Ruby's studio
        al,col=wall; al=cv2.resize(al[760:1330,580:1152],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)[...,None]/255.; plate,clean=[p*al+np.float32(col)*(1-al) for p in(plate,clean)]
    return dict(plate=plate,clean=clean,hand=hand,mouth=mouth)
def key(L,d):
    if d<=L[0][0]: return L[0][1:]
    for p,q in zip(L,L[1:]):
        if d<q[0]: u=(d-p[0])/(q[0]-p[0]); u=u*u*(3-2*u); return tuple(x+(y-x)*u for x,y in zip(p[1:],q[1:]))
    return L[-1][1:]
#      time   hand x, y   tongue   mouth open
MOVE=[(.00,  -30, 230,  .30, 0),(.10, -6, 70, .6, 1),(.17,  0, 52, 1.5, 1),(.40, 4,-34, .82, 1),(.49, 0, 50, 1.5, 1),(.70, 4,-36, .80, 1),(.77,-8,-10,.35,1),(.80,-20,8,.3,0),(.95,-26,2,.3,0)]
def over(o,l): al=l[...,3:]; return o*(1-al)+l[...,:3]*al
def frame(d,wall=None):
    P=_c.setdefault("P",None) or _c.update(P=build(wall)) or _c["P"]; hx,hy,tg,op=key(MOVE,d)
    if op>=.5:
        o=P["clean"].copy(); y,x=np.mgrid[600:980,540:860].astype(np.float32); w=np.clip((775-x)/45,0,1); s=1+(tg-1)*w; ys=np.where(y>700,700+(y-700)/s,y); o[600:980,540:860]=over(o[600:980,540:860],cv2.remap(P["mouth"],x,ys.astype(np.float32),cv2.INTER_LINEAR))
    else: o=P["plate"].copy()
    h=P["hand"]
    if d>.3:                                                     # wet: a shine on the thumb
        if "wet" not in _c: g=h.copy(); z=np.zeros(h.shape[:2],np.uint8); cv2.line(z,(600,775),(599,812),255,8,cv2.LINE_AA); cv2.circle(z,(597,834),5,255,-1,cv2.LINE_AA); z=z[...,None]/255.; g[...,:3]=g[...,:3]*(1-z)+255*z; _c["wet"]=g
        h=_c["wet"]
    return over(o,cv2.warpAffine(h,np.float32([[1,0,hx],[0,1,hy]]),(1430,1425),flags=cv2.INTER_LINEAR)).clip(0,255).astype(np.uint8)
