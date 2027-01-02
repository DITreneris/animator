"""One Sip v12: be Vale (jo scena iškirpta, traukimai eina be pertraukos); „Okay.“ kadre virvė tempia jos kumštį. Visa kita – v11.   python3 os12_film.py OUT.mkv a-b"""
import sys; AR12=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v11")
import os11_film as F11; from os11_film import *
import pataisymai_4f as C4; CG,CK=C4.G,C4.K4
# ---------- Vale tamsiame lange auksinės lūpos nebeskaitomos: lieka tik baldų nuojauta
_ta=SC.tamsus
def tamsus12(j):
    p=_ta(j)
    if j!=2: return p
    g=cv2.GaussianBlur(p,(0,0),26); return g+(cv2.GaussianBlur(p,(0,0),3)-g)*.10
SC.tamsus=tamsus12
# ---------- jungtis vietoj Vale: slysta iki galo, virvė sugauna, nurimsta (tas pats vaizdas, ta pati Pam, puodelis, krepšys)
JT=.27
def jungtis(u):
    K=A(); kumsciai(K,213,6,-5*es(u/.20)); bag(K); y0,_=pab(); q=u-.07; y=y0+(598-y0)*cl(u/.07) if q<0 else 598+6*math.exp(-q*11)*math.sin(q*30)
    kabo(K,V(6) if u<.07 else V(7) if u<.15 else V(11),(117.2,y),mix(1.5,3,cl(u/.15)),213,w=mix(2.7,2.6,cl(u/.2)),lag=mix(-1.65,0,cl(u/.2)),st=8*cl(u/.07))
    if u<.07: bruksniai(K,[(117.2+x,y-22-g_,117.2+x+.12*l,y-22-g_-l) for x,g_,l in ((-34,6,28),(-20,14,20),(14,20,26))],2.2)
    elif u<.17: bruksniai(K,[(117.2+s*9,y+b_y,117.2+s*16,y+b_y) for s in (1,) for b_y in (-14,0,14)],1.8)
    return K
@once
def pab():
    """kur jis baigia slysti paskutiniame slydimo kadre (4,933 s)"""
    LOG.clear(); s1v(4.9334); h=LOG["h"]; return h[1],h[0]
# ---------- „Okay.“: visa figūra kartu su virve (tas pats piešinys) traukiama į lango pusę ir atsilošia atgal; nelenkiama
OK0=11.95                                                    # s7 laikas, kada prasideda kadras
def trauka(w):
    """(poslinkis x, pasukimas) – du trūktelėjimai; prieš žodį ir prieš kirpimą ji tvirta"""
    d=0.
    for t0,a in ((.10,1.),(.52,.75)):
        v=w-t0
        if v>0: d+=a*(eo(v/.07) if v<.07 else math.exp(-(v-.07)*7)*math.cos((v-.07)*13))
    return -62*d+14*es(w/.08),3.0*d-2.2*es(w/.08)
C4C=sys.modules["pataisymai_4c"]
def okay(t):
    """(paveikslas, taško poslinkis): figūra, žirklės ir virvė – vienas piešinys, pasuktas apie klubus už stalo; virvė nuo kumščio į mazgą eina iš paskos"""
    w=t-OK0; dx,r=trauka(w); e=es((12.84-t)/.10); dx*=e; r*=e; c_,s_=math.cos(math.radians(r)),math.sin(math.radians(r)); HX,HY=600.,1560.
    T=lambda x,y:(HX+dx+(x-HX)*c_+(y-HY)*s_,HY-(x-HX)*s_+(y-HY)*c_); st_=CK._st
    def stumia(im,p,k,px,py,x,y,rot=0,*a,**kw): return st_(im,p,k,px,py,*T(x,y),r,*a,**kw) if k==1.98 else st_(im,p,k,px,py,x,y,rot,*a,**kw)
    CK._st=stumia
    try: im=C4C.shot_(1,0).astype(np.float32)
    finally: CK._st=st_
    X=lambda x,y:T(600+(x-375)*1.98,420+(y-160)*1.98); ex,ey=X(566,661); fx,fy=600+(566-375)*1.98,420+(661-160)*1.98; o=im.copy(); im=C4C.V3.sukta_virve(im,[(fx-250,2010),(fx-130,1850),(fx+78+dx*.5,fy+190),(ex-26,ey-22)],galas=20)
    m=np.zeros(im.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.float32([X(*q) for q in C4C.KUM[1]])*16)],1.,cv2.LINE_AA,4); m=m[...,None]; return (im*(1-m)+o*m).clip(0,255),T,w,r
def s7n(u):
    t=OK0+u
    if t>=F6.KL: return F6.s7(t)
    im,T,w,r=okay(t); K=Kadras(1,0,0); K.im=im.astype(np.float32); v=P0_.V2(t+1.85)
    if v>=.16:
        def f(c): c.translate(*T(567,886)); c.rotate(-math.radians(r)); c.rectangle(-66,-17,132,34); c.set_source_rgb(.996,.855,.655); c.fill(); c.save(); c.scale(34+12*(1-v),9+21*v); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.10,.05,.06); c.fill(); v>.5 and (c.translate(0,7*v+4),c.scale(19,8*v),c.arc(0,0,1,0,7),c.set_source_rgb(.72,.30,.30),c.fill())
        K.paint(f,False)
    for t0 in (.10,.52):
        if 0<=w-t0<.12: x,y=T(600+(300-375)*1.98,420+(628-160)*1.98); bruksniai(K,[(150+a,y-46,150+a-l,y-46+2) for a,l in ((0,70),)]+[(110,y+46,30,y+48),(190,y+60,130,y+61)],9.) if 0 else K.paint(lambda c:([(c.move_to(a,y+b),c.line_to(a-l,y+b)) for a,b,l in ((170,-52,90),(110,-78,60),(150,54,80))],c.set_source_rgb(1,1,1),c.set_line_width(8),c.stroke()),False)
    LOG.update(h=None,X=216.,ybaig=None); return F6.burbulas(K,"Okay.",40,470,262,140,(288,862),80) if 12.0<=t<12.80 else K
# ---------- visas filmas
S12=[]
for q,d in F10.SEG10:
    if q is F9.vale9: S12.append((jungtis,JT))
    elif q==11.25: S12.append((s7n,d-q))
    else: S12.append((q,d))
F10.SEG10[:]=S12; PR12=[sum(d if callable(f) else d-f for f,d in S12[:i]) for i in range(len(S12)+1)]; LEN12=PR12[-1]; N12=int(round(LEN12*30)); frame=lambda n:F10.kadras_t(n/30+1e-4)
if __name__=="__main__" and AR12: a,z=(int(x) for x in AR12[1].split("-")); F9.BU.rasyk(frame,AR12[0],a,min(z,N12))
