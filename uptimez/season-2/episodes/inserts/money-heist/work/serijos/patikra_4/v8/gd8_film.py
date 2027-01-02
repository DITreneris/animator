"""Going Down, galutinis perpiešimas (v8) pagal perziura_v5 kadrus.   . /tmp/cv/env.sh; python3 gd8_film.py OUT.mkv a-b | LAPAS.png t,t,t
Ant v6/v7 grandinės: keičiamas laikų žodynas N, mašina ties X0=285, sėdynė iš perziura_v5/sedi.py su gilesniu įlenkimu. Figūros sveikos."""
import sys; AF9=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/perziura_v5")
from going_down_kadrai import *; import inspect
N.update(krinta=1.60,grab=1.86,krato=2.66,let=4.26,sit=4.61,safe=4.81,obv=5.49,crack=6.19,svyra=6.39,griebia=6.57,snap=6.75,crash=7.13,tv=8.00,tvb=8.42,look=8.92,rem=9.30,click=9.60,dark=9.73,drop=9.87,otto=10.25,open=11.11,jump=12.15,hit=12.61,light=13.24,push=14.31,bag=15.16,catch=15.76,perf=16.63,ruby=17.81,end=20.99)
F.wide=None; G7.SUV=N["push"]+.61; SUV=G7.SUV; G.X0=CX0; F.KAM_C=KAM_A; TAIL=S3.LT-S3.ilg(S3.virves_taskai(216,(131,438)))
at=S3.at; sm=lambda L,t:S3.sup(t,[(a,None,b) for a,b in L])[1]; SK=.8
F.SHK[:]=[(N["krato"]+i*.40+a,n,r*SK,x) for i in range(4) for a,n,r,x in ((0,403,15,-5),(.067,403,8,-3),(.134,402,-1,0),(.20,402,-8,2),(.30,403,6,0),(.334,403,19,-4),(.367,403,16,-6))]
# ---------- sėdynė: gilesnis įlenkimas ir stipresnis šešėlis
_ses=S.seselis; S.seselis=lambda p,n,z=1:np.clip(_ses(p,n,z)*np.float32((1,1,1,1))*1.45,0,None) if p[...,3].max()<=1.5 else _ses(p,n,z)
def dubuo(im,dy):
    """įlenkimas po juo: tamsus dubuo su šviesia briauna ir dvi raukšlės"""
    D=CX0-330; E=[(x+D,y+dy) for x,y in S.KRASTAS if 110<=x<=196]
    def f(c):
        c.new_path(); c.move_to(*E[0]); [c.line_to(*q) for q in E[1:]]; x0,y0=E[0]; x1,y1=E[-1]; c.curve_to(x1-10,y1+28,x0+26,y0+15,x0,y0); c.close_path(); c.set_source_rgba(.36,.01,.05,.80); c.fill()
        c.move_to(x0+2,y0+1); c.curve_to(x0+26,y0+15,x1-10,y1+28,x1,y1); c.set_source_rgba(1,.52,.46,.85); c.set_line_width(2.2); c.stroke()
        for a,b_,d,e in ((x1-6,y1+12,x1+20,y1+17),(x1-16,y1+21,x1+8,y1+33)): c.move_to(a,b_); c.line_to(d,e); c.set_source_rgba(.30,.01,.05,.85); c.set_line_width(2.4); c.stroke()
    return pt(im,f)
def sedi5(im,n,dy=0.): return S.sedi(st,dubuo(im.copy(),dy),sp(n),n,dy,CX0)
G.seat_=lambda im,n,dy=0:sedi5(im,n,dy)
for m_ in (G7,F): m_.masina=masina5
# ---------- 1. kabo ten, kur „One Sip“ jį paliko; krinta; Cainas sugauna
def krit(u): return 440+90*u+1368*u*u
F.kritimas=krit
def s1(t):
    f=t-N["krinta"]; im=pam_toliau() if t<1.46 else G.BG("A1d",lambda:grip5(bg1(),405,150)); K=kadro(im,KAM_A); d=N["grab"]-N["krinta"]
    if f<0:
        if t<N["ziuri"]: S3.kabo(K,("krenta",2) if t<1.10 else ("krenta",1),(118,440-(2 if t<.97 else 0)),0,below=TAIL,lag=-3)
        else: u=t-N["ziuri"]; S3.kabo(K,("virve",10) if u<.12 else ("virve",7),(119,443 if u<.07 else 440),0 if u<.12 else 6,below=TAIL,kelmas=22,lag=-3-5*cl(u/.2)); u<.18 and S3.bruksniai(K,[(a,624+q,a+c,628+q) for a,q,c in ((88,0,-8),(172,-14,8),(166,6,8))],2.)
    else:
        y=krit(f)
        if f<d-.12: S3.kabo(K,("virve",6),(119,y),-4,below=TAIL,kelmas=22,lag=-13)
        else: virve_viena(K,f); u=cl((f-d+.12)/.12); siekia(K,mix(112,128,u),mix(483,503,u))
        if f>.05: S3.bruksniai(K,[(x,y-46-q,x,y-46-q-l*cl(f/.15)) for x,q,l in ((66,0,70),(86,26,100),(118,8,80))],2.4)
    return K.out()
PX8={401:90,402:76,403:78}
def s2(t):
    """delnas į delną; Cainas visas truputį palinksta pro langą; abu nurimsta; tyla 0,3 s; šypsena"""
    im=bg1(); u=t-N["grab"]; f=t-N["krinta"]
    if f<1.0: y=krit(f)-30; x=90-26*cl(u/.5); P=[(x+26*math.sin(s*6.0+f*5)*(.4+.6*s),y-26+370*s) for s in np.linspace(0,1,40)]; im=pt(im,lambda c_:P4e.thin(c_,P)) if y<1500 else im
    if t<N["krato"]:
        sl=sm([(0,0),(.05,0),(.17,-11),(.24,-11),(.44,1),(.5,0)],u); dy=sm([(0,0),(.05,1),(.17,10),(.24,10),(.44,1),(.5,2)],u); r=sm([(0,2),(.05,2),(.17,8),(.24,8),(.42,-2),(.50,0)],u); im=grip5(im,401,PX8[401]+sl,dy,r)
        if u<.12: im=zenk(im,[(118,490,-9,-11),(131,486,1,-14),(145,491,10,-10)],4)
    else: _,n,r,sl=F.sk(t); im=grip5(im,n,PX8[n]+sl,2,r)
    q,x0,y0,k=vaizdas(im,*KAM_A)
    if N["krato"]+.06<=t<N["let"]-.06:
        px,py=(292,101) if n==402 else (283,97); fo={402:357,403:369}[n]; dx,dy,a=(px-300)*KH,(py-fo)*KH,math.radians(r); tip=(PX8[n]+sl+150+dx*math.cos(a)+dy*math.sin(a)+12,b_(1)+19-dx*math.sin(a)+dy*math.cos(a)+6); q=zodis(q,x0,y0,k,"Vote Cain!",588,300,452,165,88,tip)
    return q
def s3a(t):
    u=t-N["let"]; d=N["sit"]-N["let"]; im=grip5(bg1(),405,150,2,13*math.exp(-u*8)*math.cos(u*13)); y=560+215*(u/d)**2; im=G.fall_lines(body(im,404,88+54*(u/d)**1.3,y,.52,5-30*u/d),88,y-92,70*cl((u-.10)/.15)); return vaizdas(im,*KAM_A)[0]
# ---------- 5. televizorius: pultelis išjungia ir jį
bob=lambda t:3.2 if int((t-N["tv"])*30+.01)//4%2 else -2.2      # mojuoja: visa figūra, tuo pačiu metu lauke ir ekrane
@G.b.once
def tvr(r):
    p,f=moja(); p=cv2.resize(p,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA); h,w=p.shape[:2]; return b.tv_pic(cv2.warpAffine(p,cv2.getRotationMatrix2D((w/2,h*.98),r,1),(w,h)))
TAMSU=np.float32((.90,.76,.70,1))
def stovi8(im,t,r=0.,dy=0.,dx=0.,tamsus=False): p,f=moja(); h,w=p.shape[:2]; p=p*TAMSU if tamsus else p; return st(im,p,.45/f,w*.52,h*.985,164+dx,SL(3)+4+dy,r)
def s5(t):
    r=bob(t); n=211 if t<N["tv"]+.10 else 214 if t<N["look"]+.06 else 215 if t<N["look"]+.18 else 216 if t<N["rem"] else 212 if t<N["rem"]+.10 else 213
    if N["tvb"]<=t<N["look"] or N["rem"]<=t<N["dark"]:
        on=t<N["click"]; im=G.BG(("TV8",n,r if on else 9),lambda:K4.det(n,tvr(r) if on else tv0(),k=.345)); q=vaizdas(im,*TV_)[0]; return q
    if t<N["dark"]: return vaizdas(stovi8(G.BG(("DV",n,r),lambda:K4.det(n,tvr(r),k=.345)).copy(),t,r),*DU)[0]
    im=G.BG("DVt",lambda:K4.det(213,tv0(),{(1,3),(2,3)},k=.345)).copy(); f=t-N["drop"]; T_=N["otto"]-N["drop"]
    if f<.17: u=max(f,0); im=stovi8(im,t,-2.2+30*u,2400*u*u,-40*u,True)
    else: q=f/T_; y=940+242*q*q; p=K2.g(115); h,w=p.shape[:2]; im=st(im,p*(TAMSU if p[...,3].max()<=1.5 else 1),.44,w/2,h/2,138+15*q,y,4-36*q)
    if f>.03: y=900+2400*f*f*.6; im=G.fall_lines(im,140,y-60,80*cl(f/.25))
    return vaizdas(im,*DU)[0]
def s7(t):
    u=t-N["otto"]; q,x0,y0,k=vaizdas(pasaulis(12.56+u),*kam([(0,*DU),(N["otto"]+.10,*DU),(N["otto"]+.44,*KAM_O)],t)); return zodis(q,x0,y0,k,"Open wide!",470,300,540,180,96,P4b.lamp226(12.56+u)) if N["open"]<=t<N["otto"]+1.78 else q
# ---------- 7. kapotas
def s8(t):
    u=t-N["hit"]; z=max(0,u-.05); e=math.exp(-z*6.)*math.cos(z*15); d=10*min(1,u/.05)*e; a=4.2*min(1,u/.05)*e; im=masina5(G.BG("G0",lambda:G.hitbase()),a,d); y=DY*a*.8+d
    if u<.20: im=dubuo(im,y); im=st(im,K2.g(508),.52,200,214,S.SX+CX0-330,S.SY+y,0)                                                             # smūgis, kartu su kėbulu žemyn
    elif u<.46: v=(u-.20)/.26; im=sedi5(im,502,y-9*4*v*(1-v)*(v<1))                                                       # kėbulas atšoka, jį kilsteli
    else: im=sedi5(im,505,y)
    im=P4b.puffs(im,u); im=b.burst(im,G.HX-6,1376,120+220*u,185+260*u,11) if u<.12 else im; return vaizdas(im,*KAM_O)[0]
# ---------- 8. krepšys
def fj(t): return G.leaf(G.lamp(G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(),t),G7.leaf_x(t))
def s10(t):
    if t<SUV: return F.s10(t)
    U=t-N["push"]; v=t-SUV; p=es((U-.18)/.46); q=ei((U-.66)/.30); im=G.bagon(fj(t),G.BAGX-44*p-8*q,-4*p-16*es((U-.50)/.24),SL(1)+2+5*es((U-.50)/.24)); e=eo((v-.06)/.12)
    if v<.06: im=cain406(im,v)
    else: im=cainas5(im,"A",mix(216,199,e),SL(1)+2-6*(1-e),mix(5,0,e))
    return vaizdas(G.seat_(im,505),*KAM_B)[0]
def cain406(im,v): s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); sv=im[s].copy(); o=im.copy(); im=st(im,K2.g(406),.50,0,368,188,b_(1)-4); im[s]=sv; return im
def s11(t):
    c=kam_b(t); w=t-N["bag"]
    if w<N["catch"]-N["bag"]:
        im=fj(t); x1,y1,r,k=krepsio_kelias(w)
        if w>.20: im=lines(im,[(x1-28,y1-44,min(170,190*w)),(x1,y1-54,min(200,230*w)),(x1+28,y1-44,min(150,170*w))])
        im=st(im,b.bagl(),k,630,600,x1,y1,r); q=w-.26
        im=cainas5(im,"A",199-4*cl(w/.12),SL(1)+2+2*cl(w/.12)) if w<.14 else cainas5(im,15,192,SL(1)+3,3) if w<.26 else cainas5(im,16,190,SL(1)+4,3*math.exp(-q*8)*math.cos(q*26)-1)
        return vaizdas(G.seat_(im,505 if w<.20 else 506),*c)[0]
    v=t-N["catch"]; fr=int(v*30+.01); im=G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)); im=G.inwh(G.lamp(im,t),12); z=max(0,v-.07); e=min(1,(v+.033)/.10)*math.exp(-z*5.5)*math.cos(z*14); a,d=2.6*e,6.5*e; im=masina5(im,a,d) if v<1.1 else im; y=DY*a*.8+d
    n="kelia" if fr<4 else "veido" if fr<8 else "krutines" if fr<15 else 507 if fr<19 else 118; im=sedi5(im,n,y)
    if fr<4: X,Y=122,1262+y; im=zenk(im,[(X+s*q,Y+e_,s*14,f) for s,q,e_,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))])
    q,x0,y0,k=vaizdas(im,*c); return zodis(q,x0,y0,k,"Perfetto.",470,560,450,178,96,(133,1311)) if N["perf"]<=t<N["perf"]+.90 else q
PL8=[(0.,lambda t:F.sena(t)),(N["lauk"],s1),(N["grab"],s2),(N["let"],s3a),(N["sit"],F.s3),(N["snap"],F.s4a),(N["crash"],F.s4),(N["tv"],s5),(N["otto"],s7),(N["hit"],s8),(N["light"],F.s9),(N["push"],s10),(N["bag"],s11),(N["ruby"],lambda t:F.sena(G.T["ruby"]+t-N["ruby"]))]
def frame(n): t=n/FPS+1e-4; f=[q for q in PL8 if t>=q[0]-1e-6][-1][1]; return np.asarray(f(t)).clip(0,255).astype(np.uint8)
if __name__=="__main__" and AF9:
    if AF9[0].endswith(".png"):
        L=[]
        for x in AF9[1].split(","): a=cv2.resize(frame(int(float(x)*FPS+.5)),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%6); cv2.imwrite(AF9[0],np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)]))
    else:
        a,z=(int(x) for x in AF9[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF9[0]],stdin=subprocess.PIPE)
        for n in range(a,min(z,int(round(N["end"]*FPS)))): p.stdin.write(cv2.resize(frame(n),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
