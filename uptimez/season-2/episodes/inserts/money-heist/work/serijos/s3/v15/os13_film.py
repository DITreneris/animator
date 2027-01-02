"""One Sip v13: po keturių auditų – virvė, stalas ir jis viena mašina; puodelis ant galvos (spūst, šuoliukas, tyla, akys aukštyn, nuslysta, du dzinkt); kava; „Basta!“ galva; trumpesnės pauzės. Visa kita – v12.
   flock /tmp/render.lock python3 os13_film.py OUT.mkv a-b | LAPAS.png t,t,t plotis stulpeliai"""
SRC=[]; import sys,re; AR13=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/s3/v12","/home/claude/ag/heist/serijos/bendri"]
import os12_film as F12; from os12_film import *; import inspect; from krasto import tamsus_krastas
OSK=sys.modules["one_sip_kadrai"]; H13="/home/claude/ag/heist/serijos/s3/v13/"
def visur(v,nauja):
    for m_ in list(sys.modules.values()):
        if callable(getattr(m_,v,None)) and getattr(m_,"__file__",None) and "/heist/" in str(m_.__file__): setattr(m_,v,nauja)
_kb=(tamsus_krastas(SC.krepsys()[0]),1.); visur("krepsys",lambda:_kb)
# ---------- kava: kai išsiliejo (5,7 s), puodelis visur tuščias – matosi tik geltona vidinė sienelė (os6_scena.puodelis, pilnas=False)
# ---------- „Okay.“: naujas švarus įrašas, lūpos pagal jį
OKW=H13+"balsai/okay_02.wav"; P0_.V2=P0_.garsumas(OKW,13.85)
# ---------- „Basta!“: galva tokio pat dydžio kaip kituose vaizduose
KB13=.118*float(__import__("os").environ.get("KBX","1.13")); OSK.KB=KB13
# ---------- virvė, stalas ir jis – viena mašina: R (nuo Pam palangės iki jo kumščio) + stalo kelias visada tas pats
RB0=134.; R_=lambda X,b=RB0:b-(X-213); R2=103.; X9=280.
def vykd(s,name,*L):
    for a,b in L: assert a in s,a; s=s.replace(a,b)
    SRC.append(s); exec(s,globals())
def laisvas_kabo():
    """kabo: kai jis po Pam palange, laisvas galas apeina krepšį ir palangę iš išorės ir kabo ore"""
    s=inspect.getsource(F6.kabo); a=s.index("    if drape:"); b=s.index("    else: P=[a]+bez(b,((b[0]+u[0]*L*.22"); s=s[:a]+"""    if drape: D=drape; X_,Y_=mix(b[0]-3,105.5,D),mix(b[1]+45,572.,D); q=(X_,Y_); c1,c2=(b[0]+u[0]*26,b[1]+u[1]*26),(mix(b[0]-2,112,D),mix(b[1]+30,549,D)); m=ilg(bez(b,(c1,c2,q))); g_=Y_+max(20,L-m); P=[a]+bez(b,(c1,c2,q),((X_-1,Y_+14),(X_+.5+lag*.3,Y_+28),(X_+.5+lag*.5,mix(Y_,g_,.55))),((X_+.5+lag*.7,mix(Y_,g_,.72)),(X_+.5+lag,mix(Y_,g_,.9)),(X_-.5+lag,g_)))
"""+s[b:]; exec(s,vars(F6).copy() | {"mix":mix},_L:={}); return _L["kabo"]
kabo13=laisvas_kabo()
AFL=lambda AF,R,t:(lankas(R,AF(t-.10))[0]-lankas(R,AF(t))[0])*1.7     # laisvas galas vėluoja 3 kadrus
# 0–4,70 s
def _pr():
    s=inspect.getsource(F10.pradzia); return s
vykd(_pr(),"pradzia13",("def pradzia(","def pradzia13("),("h1=lankas(108,15)","h1=lankas(107,15)"),("R_=sm([(.40,112),(.46,118),(.60,125)],t)","R_=134-(X-213)+3.5*(math.exp(-(t-.58)*7)*math.cos((t-.58)*24) if t>.58 else 0)"),("lag=(a-15)*1.1","lag=(lankas(R_,sm([(.40,15),(.52,16),(.66,9),(.90,18),(1.10,12.6)],t-.10))[0]-h[0])*1.7"))
s=inspect.getsource(F8.s1)
for a,b in (("def s1(","def s1w("),("[(.13,V(13)),(.40,V(14)),(.56,V(12)),(.96,V(14)),(1.16,V(16)),(1.27,V(15)),(2.22,V(16))]","[(.13,W(11)),(.40,V(5)),(.56,V(10)),(.80,V(11)),(1.10,W(2)),(1.27,W(3)),(2.22,W(2))]"),("rot=-.85*a; AA","rot=(15.5-a)*.95; AA"),
 ("lag=(a-15)*-1.6 if t<2.5 else (a-15)*1.1","lag=AFL(AF,R,t)"),('burbulas(K,"Perfetto.",520,880,400,150,tsk(K,160,457),80,"l")','burbulas(K,"Perfetto.",24,690,262,112,tsk(K,100,483),58,"b")'),("    bag(K); w,st=RW,0.\n","    bag(K); w,st=RW,0.\n    if t<1.10: return pradzia13(K,t,X)\n"),("if t<.13:","if 0:"),
 ("X=mix(226,213,ei((t-.45)/.13))","X=mix(240,213,ei((t-.45)/.13))"),("[(2.50,0),(2.68,11),(2.90,11),(3.02,0),(3.50,0),(3.68,21),(3.92,21),(4.04,0)]","[(2.50,0),(2.68,20),(2.90,20),(3.02,0),(3.50,0),(3.68,34),(3.92,34),(4.04,0)]"),("d=(X-213)/21","d=(X-213)/34"),
 ("(.58,125)","(.58,134)"),("(1.14,11.5),(1.40,16.5),(1.66,13.5),(1.95,15.5),(2.30,15)","(1.14,11.5),(1.40,16.),(1.60,14.7),(1.76,15),(2.30,15)"),("R=125-(X-213)*(1.1 if t<3.3 else 1.55)","R=134-(X-213)"),
 ("po=poza(t,[(4.08,V(6)),(4.30,V(11)),(4.45,V(7)),(4.68,V(10)),(4.83,V(6))]); R=np.interp(t,[4.08,4.14,4.30,4.45,4.50,4.68,4.83,4.95],[125,131,168,168,173,207,207,222]); a=mix(14,13.5,cl((t-4.08)/.3)); rot=1.5","po=poza(t,[(4.08,V(6)),(4.22,V(11)),(4.42,V(7)),(4.52,V(10)),(4.68,V(6)),(4.78,V(11))]); R=ropas(t); AF=lambda t_:14; a=14.; rot=1.5+3*math.sin(math.pi*cl((t-4.42)/.16))-3*math.sin(math.pi*cl((t-4.68)/.16))"),
 ("for z in (t-4.30,t-4.68)","for z in (t-4.22,)"),("w=mix(RW,2.7,cl((t-4.08)/.7))","w=RW"),("h=(mix(h[0],117.2,cl((t-4.55)/.35)),h[1]); ",""),("if 4.12<=t<4.30 or 4.48<=t<4.68 or t>=4.86:","if 4.10<=t<4.24:"),("if 4.30<=t<4.40 or 4.68<=t<4.78:","if 4.22<=t<4.32:")): assert a in s,a; s=s.replace(a,b)
s,n_=re.subn(r"(?<![A-Za-z_])a=sm\((\[[^\]]*\]),t\)",r"AF=lambda t_:sm(\1,t_); a=AF(t)",s); assert n_==2,n_
def ropas(t):
    """po antro traukimo paslysta vieną griebį, tada dviem griebiais lipa aukštyn"""
    return sm([(4.08,134),(4.22,150),(4.42,150),(4.56,136),(4.68,136),(4.82,122),(4.97,122),(5.11,R2)],t)
SRC.append(s); exec(s,globals())
JT13=.27; HO0,HO1=2.24,2.49                                   # iš pozos su ranka prie kaktos išimta .25 s
def s1f(u): t=u if u<HO0 else u+HO1-HO0; return s1w(F8.kadras(int(t*30+.01))/30+1e-4)          # kas antrą kadrą, greitose vietose kas kadrą
def jungtis13(u):
    t=4.95+u; K=A(); kumsciai(K,213,6,-5*es(u/.20)*0-5); bag(K); return kabo(K,V(7) if u<.02 else V(10) if u<.16 else V(11),lankas(ropas(t),14),1.5+3*math.sin(math.pi*cl((t-4.97)/.16)),213)
# ---------- didysis traukimas, puodelis, tyla
SLIP=7.95; MS,CL1,CL2=7.33,7.63,7.76; ZIURI=7.06; GX,GY=361.,255.5; CUPX=380.; END3=8.55
def stalo_x(t): return float(np.interp(t,[J1,5.965,6.0,6.05,JRK,6.233,6.267,6.30,6.333],[213,224,237,234,234,252,267,277,X9+2]))-2*es((t-6.37)/.1)
P13=[(JRK,250,343,-5),(6.233,249,329,-10),(6.267,252,315,-15),(6.333,262,298,-20),(KNOCK,273,284,-24),(6.50,281,250,-26),(6.60,297,234,-20),(6.70,323,231,-10),(6.78,347,241,0),(LAND,GX,GY,6)]
def spaudzia(t): n=int(round((t-LAND)*30)); return 3.2 if n in (0,1) else 0.
def puodas13(t):
    if t<LAND: return tuple(float(np.interp(t,[q[0] for q in P13],[q[i] for q in P13])) for i in (1,2,3))
    n=int(round((t-LAND)*30))
    if t<MS: return GX,GY+(3.2 if n<2 else -3.2 if n==2 else -5. if n==3 else -3.4 if n==4 else 0),(5 if n<2 else 1 if n<5 else 3)
    u=t-MS
    if u<.13: w=u/.13; return GX+17*w**1.5,GY+4*w*w,3+24*w*w
    if t<CL1: w=(u-.13)/(CL1-MS-.13); return GX+17+2*math.sin(math.pi*w)+(CUPX-GX-17)*w,GY+4+(331-GY-4)*(.25*w+.75*w*w),27-17*w
    if t<CL2: w=(t-CL1)/(CL2-CL1); return CUPX,331-9*4*w*(1-w),10*math.cos(math.pi*w)
    w=t-CL2; z=t-SLIP; return CUPX,331.,-9*math.exp(-w*9)*math.cos(w*34)+(6*math.exp(-z*8)*math.sin(z*36) if z>0 else 0)
@once
def pam_tiesiai():
    """tas pats piešinys, vyzdžiai tiesiai į mus (piešinyje jie pakelti)"""
    p,f=naujas("pam_traukia_2"); p=p.copy(); k=1190/900.; h,w=p.shape[:2]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.scale(k,k)
    for cx,cy,px,py in ((381.5,179.,378,200.),(496.5,201.5,491,222.)):
        c.save(); c.translate(cx,cy); c.rotate(math.radians(10.3)); c.rectangle(-40,5.5,80,60); c.clip(); c.scale(29.5,31.5); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip(); c.rectangle(cx-60,cy-60,120,120); c.set_source_rgb(1,1,1); c.fill(); c.arc(px,py,12.2,0,7); c.set_source_rgb(.20,.09,.07); c.fill(); c.restore()
    s.flush(); b_=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); al=b_[...,3:]/255; return np.dstack([p[...,:3]*(1-al)+b_[...,:3]*p[...,3:],p[...,3:]]).astype(np.float32),f
def atsilosia13(K,X,rot=0,t=0.):
    a=(X-1,350+spaudzia(t)); f=naujas("pam_traukia_2") if ZIURI<=t else pam_tiesiai(); P(K,f,*a,60,760,k=KT2,rot=rot,clip=(213,203,393,326)); stalviete(K,X,None); return lambda:(P(K,pagal(f,TRAUKIA2),*a,60,760,k=KT2,rot=rot,clip=(213,203,393,376)),rem(K))
TRAUKIA2,KT2=OSK.TRAUKIA2,OSK.KT2
jh=lambda t,X:lankas(R2-(X-213)+(1.5*es((t-5.75)/.1) if t<J1 else 0),mix(14,3.2,cl((X-213)/67)))
s=inspect.getsource(F8.s3)
for a,b in (("def s3(","def s3w("),("w=2.6","w=3.3"),("w=4.3","w=3.5"),('X=213 if t<JRK else float(np.interp(t,[JRK,6.233,6.267,6.30,6.333],[215,228,242,249,252]))-2*es((t-6.37)/.1) if s<0 else mix(250,209,ei(s/.16))',"X=stalo_x(t) if s<0 else mix(X9,209,ei(s/.16))"),
 ("kumsciai(K,X,6+3*es((t-5.97)/.1),0,42,None)","kumsciai(K,X,6+3*es((t-5.76)/.1)*(t<J1)-7*cl((X-213)/21)+2*es((t-6.10)/.08),0,42-5*cl((X-213)/21),None)"),
 ("atsilosia(K,X,0 if t<6.30 else -3+(1.4*math.exp(-q*9)*math.cos(q*30) if q>0 else 0)+(.9 if 0<=t-LAND<.07 else 0))","atsilosia13(K,X,0 if t<6.30 else -3+(1.4*math.exp(-q*9)*math.cos(q*30) if q>0 else 0),t)"),("puodas(t)","puodas13(t)"),("(229,343,-5) if t<JRK","(X+16,343,-5) if t<JRK"),("pliupsnis(K,251-14*z","pliupsnis(K,268-14*z"),("puodelis(K,*c,t<6.50)","puodelis(K,*c,t<6.44)"),
 ("if 0<=s-.41<.14: bangos(K,[(CUP1+e,301,CUP1+e*1.3,293) for e in (-11,-2,7)],1.7)","if 0: bangos(K,[(CUPX-18,327+d,CUPX-27,325+d*1.8) for d in (0,-7)],1.7)"),
 (" bag(K) if 0 else None; bag_(K); return K"," return K"),("y=598+1.5*es((t-5.97)/.1); kabo(K,V(11) if t<JRK else V(5),(117.2,y),3,X,w=3.3,st=8 if t<JRK else 0)","h=jh(t,X); bag_(K); kabo(K,V(11) if t<J1 else V(5) if t<6.03 else V(10),h,1.5,X,w=RW if t<J1 else 3.3,lag=(jh(t-.1,stalo_x(t-.1))[0]-h[0])*1.5)"),
 ("h=(117.6,560) if t<6.267 else (118,505); bag_(K); kabo(K,V(7),h,-4,X,w=3.5,lag=8)","h=jh(t,X); bag_(K); kabo(K,V(7),h,-4,X,w=3.5,lag=-9)"),
 ("po,y=(V(7),452) if t<6.333 else (V(7),412)","po=V(7); y=jh(t,X)[1]"),("(V(10),389) if n<2 else (W(8),395) if n<4","(V(10),395) if n<2 else (W(8),397) if n<4"),("(W(8),397+14*ei((q-.367)/.10)) if n<14 else (W(10),411+5*math.exp(-(q-.467)*8)*math.cos((q-.467)*26))","(W(8),397) if n<14 else (W(10),399+2*math.exp(-(q-.467)*8)*math.cos((q-.467)*26)) if t<7.20 or t>=7.84 else (W(8),398)"),
 ("h=(mix(150,165,cl((t-6.30)/.06)),y); kabo(K,","bag(K); h=(jh(t,X)[0] if q<0 else 165.,y); kabo13(K,"),("drape=y<425,pries=lambda:bag(K)","drape=cl((t-6.25)/.17)"),("lag=6*math.exp(-max(q,0)*3)*math.cos(max(q,0)*10)","lag=-9*math.exp(-max(q,0)*3)*math.cos(max(q,0)*10)"),
 ("R=mix(50,128,ei(z)) if z<1 else 128+6*math.exp(-(s-.24)*6)*math.sin((s-.24)*18)","R=R2-(X-213)+(6*math.exp(-(s-.16)*6)*math.sin((s-.16)*18) if s>.16 else 0)"),("[(SLIP,6),(SLIP+.24,20),(SLIP+.36,25),(SLIP+.42,25),(SLIP+.66,12),(8.30,17)]","[(SLIP,4),(SLIP+.24,19),(SLIP+.34,24),(SLIP+.40,24),(SLIP+.62,13)]"),("lag=(a-16)*1.2","lag=(a-16)*-1.1"),
 ("if 0<=t-LAND<.14:","if 0<=t-LAND<.10:")): assert a in s,a; s=s.replace(a,b)
SRC.append(s); exec(s,globals())
# ---------- po kirpimo virvė persisveria per kumštį ir nukaba (tas pats dėsnis kaip Going Down v13)
def nukaba(f,q,lag=0.):
    q=cl(q); h=mix(27,3.2,q**1.6); w=mix(25,8.5,es(q)); P=bez(f,((f[0]-.5,f[1]-h*1.33),(f[0]+w,f[1]-h*1.33),(f[0]+w,f[1]+2)),n=22); L=U-ilg(P); a=7*(1-q)+lag; x,y=P[-1]
    return P+bez((x,y),((x+.5,y+L*.33),(x+a*.3,y+L*.5),(x+a*.55,y+L*.66)),((x+a*.75,y+L*.8),(x+a,y+L*.9),(x+a,y+L*.995)),n=24)[1:]
s=inspect.getsource(F10.rope1)
for a,b in (("def rope1(","def rope1w("),("P=kilpa(f,(x,y),U)","P=kilpa(f,(x,y),U) if u<.68 else nukaba(f,.5+.5*es((u-.68)/.20))"),("P=laisva(f,(x0_-14*es(w/.3),y0+60*w+240*w*w),5*cl(w/.15),w)","P=nukaba(f,1.,6*cl(w/.15))")): assert a in s,a; s=s.replace(a,b)
SRC.append(s); exec(s,globals()); F11.rope1=rope1w
# ---------- visas filmas
def sena(f,d0): return lambda u:f(F8.kadras(int((d0+u)*30+.01))/30+1e-4)
S13=[]
for q,d in F10.SEG10:
    if q is F12.jungtis: S13+=[(jungtis13,JT13)]
    elif S13==[]: S13.append((s1f,4.95-HO1+HO0))
    elif len(S13)==2: S13.append((lambda u:s3w(F9.P0T+u),END3-F9.P0T))
    elif q==8.30: S13+=[(8.30,9.35),(9.50,10.50)]
    else: S13.append((q,d))
F10.SEG10[:]=S13; PR13=[sum(d if callable(f) else d-f for f,d in S13[:i]) for i in range(len(S13)+1)]; LEN13=PR13[-1]; N13=int(round(LEN13*30)); frame=lambda n:F10.kadras_t(n/30+1e-4)
if __name__=="__main__" and AR13:
    if AR13[0]=="laikai": print([round(x,3) for x in PR13],N13,[(getattr(f,"__name__",f),d) for f,d in S13])
    elif AR13[0].endswith(".png"):
        w=int(AR13[2]); c=int(AR13[3]); L=[]
        for x in AR13[1].split(","): i=cv2.resize(F10.kadras_t(float(x)+1e-4),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,x,(4,w*16//9-6),0,.55,(0,255,255),2); L.append(i)
        L+=[L[0]*0]*(-len(L)%c); cv2.imwrite(AR13[0],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
    else: a,z=(int(x) for x in AR13[1].split("-")); F9.BU.rasyk(frame,AR13[0],a,min(z,N13))
