"""One Sip, peržiūra: tik pakeistos scenos, tik kadrai.   . /tmp/cv/env.sh; python3 one_sip_kadrai.py [vardas ...]   -> one/*.png
Vaizdai: A (abu), V (Vale ir vagis, naujas, vietoj B), M (mazgas arčiau, naujas, vietoj C 9,1 s). Piešiniai sveiki; kodu pasuktas tik Vale žvilgsnis (vyzdžiai)."""
import sys,inspect; AR=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v7")
from os7_film import *; import os6_scena as SC,os6_film as F6
OUT="/home/claude/ag/heist/serijos/perziura_v5/one/"; V_=(3.25,66,440); M_=(5.4,200,150); m_=(12.,193,312); F6.PZ2[("virve_sonas",5)]=(70,49,440,None,300); F6.PZ2[("virve",5)]=(98,76,455,None,None)
_k=SC.kava; SC.kava=lambda a,s,n:_k(a,s,n) if (s,n) in SC.KAVA else a
@once
def vale_k(n):
    """Vale su žvilgsniu į šoninį langą: vyzdžiai akies viduje paslinkti į kairę"""
    p,f=vale("D",n); p=p.copy()
    def g(c):
        for x,y,x0,x1 in ((217.5,112,201.5,233),(279,111,264.5,295.5)):
            c.save(); c.rectangle(x0,109.6 if x<250 else 108.6,x1-x0,17); c.clip(); c.new_path(); c.arc((x0+x1)/2,110.5,15.2,0,7); c.clip(); c.rectangle(x-9.5,100,19.5,21.5); c.set_source_rgb(1,1,1); c.fill(); c.arc(x-7.6,y,7.9,0,7); c.set_source_rgb(.12,.085,.09); c.fill(); c.restore()
    h,w=p.shape[:2]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); g(cairo.Context(s)); s.flush(); b=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); a=b[...,3:]/255; return np.dstack([p[...,:3]*(1-a)+b[...,:3]*p[...,3:],p[...,3:]]).astype(np.float32),f
A=lambda:fonas(*A_)
def ranka(K,X,cup,rot,hx=281.,pil=True,kava_=None):
    a=(hx,305.); sp=(14.5,(305-212)/KP); P(K,pam3L(),*a,*sp,rot=4,clip=GLASS); stalviete(K,X,cup,rot=rot,pilnas=pil); P(K,pam3L(),*a,*sp,rot=4,clip=(hx-13,300,hx+50,376)); rem(K)
def os(K): return burbulas(K,"One sip.",498,226,272,122,(872,352),64,"b")
# ---------- 1. pirma sekundė: jis nušoka, virvė trūkteli, tik tada puodelis išslysta iš pirštų
def a1():
    K=A(); ranka(K,226,270,0); v=virves_taskai(226,(163.2,470)); K.paint(lambda c:virve(c,v)); rysys(K,226); Q=bez((163.2,470),((162.8,520),(166,560),(150,581.5)),((136,583),(121,579),(117.4,592))); g=LT-ilg(v)-ilg(Q); K.paint(lambda c:(virve(c,Q+bez((117.4,592),((115.5,620),(119,660),(117,592+g)))),palange(c,1),kutas(c,117,592+g,0,8))); K.stick(deda(),.50,6,6+335.5,119,586.5); return os(K)
def a2(): K=A(); ranka(K,226,270,0); bag(K); h=lankas(84,24); kabo(K,("virve",13),h,-20,226,A=9,lag=-20); bruksniai(K,[(h[0]+58,h[1]-52,h[0]+44,h[1]-60),(h[0]+60,h[1]-36,h[0]+45,h[1]-42),(h[0]+59,h[1]-20,h[0]+46,h[1]-23)],2.); return os(K)
def a3():
    K=A(); ranka(K,226,270,5); bag(K); kabo(K,("virve",14),lankas(112,15),-12,226,w=2.9,lag=6); spinduliai(K,166,358,9,20,-3.0,-1.1,5,2.4); bangos(K,[(231+s*a,368+b,231+s*(a+8),368+b+d) for s,a,b,d in ((1,13,-4,-3),(1,13,4,3),(1,12,0,0))],2.); return os(K)
def a4():
    K=A(); ranka(K,217,241,-9); bag(K); kabo(K,("virve",14),lankas(119,16),-13,217,w=3.2,lag=2); pliupsnis(K,246,310,-40,.55); bangos(K,[(262,y,262+l,y) for y,l in ((326,12),(333,19),(340,13))],1.9); bangos(K,[(330,y,330+l,y) for y,l in ((352,30),(358,20))],1.7); return os(K)
def a5():
    K=A(); ranka(K,213,229,15); bag(K); kabo(K,("virve",12),lankas(125,11),-9,213,lag=-4); pliupsnis(K,234,306,-52,.95); F6.smugis(K); return K
# ---------- 2, 3. traukimai sulenktom rankom; puodelis lieka prie lango krašto, toliau už jos kumščių
def kumsciai(K,X,rot,tilt=0,dx=42,cup=16):
    f=pam5(); a=(X+dx,339); P(K,f,*a,64,190,rot=rot,clip=(213,203,393,326)); stalviete(K,X,None); cup is not None and puodelis(K,X+cup,343,tilt); P(K,pagal(f,RANKOS7),*a,64,190,rot=rot,clip=(213,324.5,393,376)); rem(K)
def b1(po=("virve",5),R=101,q=17,r=-2,lag=2,l=True):
    K=A(); bag(K); kumsciai(K,224,3,-5); h=lankas(R,q); kabo(K,po,h,r,224,lag=lag)
    if l: bangos(K,[(221,y,221-d,y) for y,d in ((343,6),(349,7),(355,6))],1.8); bruksniai(K,[(h[0]+x,h[1]+150,h[0]+x,h[1]+159) for x in (4,14,24)],2.)
    return K
def b2(): return b1(("virve",7),103,23,-7,9,False)
def b3(): return b1(("virve",11),103,20,-4,2,False)
def b4(): return b1(("virve",10),103,13,2,-9,False)
def b5():
    K=A(); bag(K); kumsciai(K,234,-5,-8,36); h=lankas(90,16); kabo(K,("virve",6),h,0,234,w=3.1,lag=6); bangos(K,[(231,y,231-d,y) for y,d in ((343,12),(349,16),(355,12))],2.); bruksniai(K,[(h[0]+x,h[1]+148,h[0]+x,h[1]+166) for x in (2,14,26)],2.2); return K
# ---------- 4. Vale
def val(n,y=590,po=("virve",11),rot=3,tamsu=False,lag=0,st=8):
    K=fonas(*V_,lit=() if tamsu else (2,)); bag(K)
    if not tamsu: K.stick(vale_k(n),.34,249,0,CX[0]+85,655,clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4))
    kabo(K,po,(117.2,y),rot,213,w=2.6,lag=lag,st=st); return K
def c1(): K=val(1,572,("virve_sonas",5),0,lag=-6,st=0); bruksniai(K,[(x,540-g,x,540-g-l) for x,g,l in ((84,-8,34),(97,4,26),(72,-18,30))],2.4); return K
def c2(): return val(1)
def c3(): K=val(13); return K
def c4(): return val(13,tamsu=True)
# ---------- priežastis: visu kūnu, vienintelis ilgas atsilošimas
def d1(): K=A(); bag(K); kumsciai(K,213,6,0,42); kabo(K,("virve",11),(117.2,598),3,213,w=2.6,st=8); return K
KT2=.133                                                               # pam_traukia_2 (Gemini, sausio 2, 9:07): trumpos sulenktos rankos, galva 65 vienetai
TRAUKIA2=[[(-8,575),(110,575),(170,632),(262,652),(330,490),(410,490),(402,508),(340,572),(318,612),(314,650),(306,678),(303,720),(296,752),(284,772),(262,771),(130,742),(-8,742)],[(301,720),(303,672),(322,652),(352,654),(378,640),(412,642),(444,664),(458,697),(482,698),(606,726),(652,572),(652,480),(820,480),(700,836),(640,852),(430,800),(412,801),(388,803),(345,798),(312,776),(312,748)]]
def atsilosia(K,X,rot=0,hx=18,hy=350): a=(X+hx,hy); f=naujas("pam_traukia_2"); P(K,f,*a,60,760,k=KT2,rot=rot,clip=(213,203,393,326)); stalviete(K,X,None); return lambda:(P(K,pagal(f,TRAUKIA2),*a,60,760,k=KT2,rot=rot,clip=(213,203,393,376)),rem(K))
def d2():
    K=A(); bag(K); r=atsilosia(K,244); puodelis(K,236,325,-15); r(); h=(118,520); kabo(K,("virve",7),h,-4,244,w=4.3,lag=8); bangos(K,[(241,y,241-d,y) for y,d in ((349,20),(355,26),(361,18))],2.2); bruksniai(K,[(h[0]+x,h[1]+150+g,h[0]+x,h[1]+150+g+l) for x,g,l in ((-28,0,60),(-4,16,76),(24,4,56))],2.4); spinduliai(K,166,358,9,20,-3.0,-1.1,5,2.4); return K
def d3():
    K=A(); r=atsilosia(K,250,-3); r(); y=397
    kabo(K,("virve_sonas",9),(165.,y),0,250,lag=5,flip=True,drape=True,pries=lambda:bag(K)); K.paint(lambda c:palange(c,0)); v=virves_taskai(250,(165.,y)); K.paint(lambda c:(c.rectangle(150,340,70,26),c.clip(),virve(c,v))); bruksniai(K,[(x_+s*7,y_+7*e,x_+s*(7+l),y_+(7+l)*e) for x_,y_,s,e,l in ((157,379,-1,.12,11),(159,386,-1,.7,10),(218,379,1,.12,11),(217,386,1,.7,10))],2.8,(.99,.95,.80)); puodelis(K,257,306,-20,True); pliupsnis(K,252,279,-120,.6); return bangos(K,[(247+d,318,246+d*1.2,328) for d in (-9,0,9)],1.6)
# ---------- 5. mazgas arčiau
def e2(): return e1(m_)
def e1(v_=M_):
    K=fonas(*v_); P(K,pam(13),262,324,138,236,rot=9,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); v=virves_taskai(216,(132,478)); K.paint(lambda c:virve(c,v)); rysys(K,216); return bangos(K,[(226+15*math.cos(a),370+14*math.sin(a),226+27*math.cos(a),370+23*math.sin(a)) for a in (.75,1.2,1.65,2.1,2.55)],2.2)
# ---------- 6. puodelis nedingsta; jis po kirpimo toje pačioje vietoje
_s=inspect.getsource(k10).replace("def k10(","def k10p(").replace("stalviete(K,X,None)","stalviete(K,X,CUP1,cy=331,pilnas=False)"); assert "pilnas=False" in _s; exec(_s)
def f1(): return k10p(rot=-13,fonas_=A,bub=(520,812,268,142),galas=749.)
def f2():
    K=A(); ranka(K,213,229,0); bag(K); kabo(K,("virve",15),lankas(112,16),-13,213); return burbulas(K,"Perfetto.",520,880,400,150,tsk(K,147,441),80,"l")
def f3():
    """po čikšt: tas pats aukštis kaip prieš jį (kumštis 438)"""
    K=A(); bag(K); s=inspect.getsource(F6.s8); i=s.index("P(K,pam2b()"); j=s.index("    u=t-13.70"); g_=dict(globals(),K=K); exec(s[i:j].strip(),g_); kabo(K,("krenta",2),(118,440),0,below=LT-ilg(virves_taskai(216,(131,438))),lag=-3); return K
VISI=dict(a1=a1,a2=a2,a3=a3,a4=a4,a5=a5,b1=b1,b2=b2,b3=b3,b4=b4,b5=b5,c1=c1,c2=c2,c3=c3,c4=c4,d1=d1,d2=d2,d3=d3,e1=e1,e2=e2,f1=f1,f2=f2,f3=f3)
if __name__=="__main__":
    for k,f in VISI.items():
        if not AR or k in AR: cv2.imwrite(OUT+k+".png",f().out())
