"""One Sip (3 serija), kadrai v4.   . /tmp/cv/env.sh; python3 os6_kadrai.py [vardas ... | lapas]  -> st/NN.png, One_Sip_kadrai_v4.png
Virvė iki kirpimo VISADA pririšta prie kairės stalo kojos.  Stalas X: 1-2: 213 | 3: 224 | 4: 240 | 5-6 už kadro | 7: 254 | 8: 209 | 9-13: 216"""
import sys,os; ARGS=sys.argv[1:]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v6")
from os6_scena import *
def P(K,sp,x,y,px=0,py=0,k=KP,**kw): return K.stick(sp,k,px,py,x,y,**kw)
def tsk(K,x,y): return ((x-K.x0)*K.S,(y-K.y0)*K.S)
CUP0,CUP1,SCIS=36,374,101                                              # puodelis nuo stalo kampo; puodelis po šuolio; žirklės nuo stalo kampo
def stalviete(K,X,cup=None,knot=True,scis=True,cy=343.,rot=0,pilnas=True):
    desk(K,X)
    if knot: K.paint(lambda c:(c.rectangle(GLASS[0],GLASS[1],GLASS[2]-GLASS[0],376.5-GLASS[1]),c.clip(),mazgas(c,X)))
    if scis: zirkles(K,X+SCIS)
    if cup: puodelis(K,cup,cy,rot,pilnas)
    return K
def rem(K): return K.paint(lambda c:(c.rectangle(393,190,12,193),c.set_source_rgb(*INKH),c.fill(),c.rectangle(402.4,190,4.4,193),c.set_source_rgb(.38,.455,.58),c.fill()))       # priekinio lango dešinys rėmas: viskas kambaryje lieka už jo
# ---------- Filipe ant virvės
def sukis(dx,dy,rot): a=math.radians(rot); return dx*math.cos(a)+dy*math.sin(a),-dx*math.sin(a)+dy*math.cos(a)        # kaip stick(): teigiamas kampas prieš laikrodžio rodyklę
def filipe(K,sheet,n,x,y,ry,top,tail=None,rot=0,flip=False,k=KF,loose=None,P0=None,P2=None,X=None,pries=None,plot=8.,galas=False):
    """visa figūra iš lapo; x,y – virvės ašis ties lapo eilute ry. Piešinio virvė virš eilutės top ir žemiau eilutės tail nuimama (tik jos pačios stulpelis), jos vietoje ta pati virvė iš kodo:
    nuo P0 įtempta ir tiesi iki jo kumščio, po juo – laisvas galas loose (Bezier poslinkiai nuo tos vietos, kur virvė išeina iš jo kojų); galas: matosi išsiūręs virvės galas"""
    p,f=fil(sheet,n); p=p.copy(); rx=vx(sheet,n,top-4); W=p.shape[1]/f; s=-1 if flip else 1
    def namo(px,py): u,v=sukis((px-rx)*s*k,(py-ry)*k,rot); return x+u,y+v
    c=rx; p[:int(top*f),int((c-plot)*f):int((c+plot)*f)]=0
    if tail:
        for r in range(int((tail-7)*f),p.shape[0]): c=vx(sheet,n,r/f); p[r,int((c-plot)*f):int((c+plot)*f)]*=max(0.,1-(r/f-tail+7)/7)        # pamažu, kad sandūros nebūtų
    if loose:
        a,b=namo(vx(sheet,n,tail-14),tail-14),namo(vx(sheet,n,tail),tail); e=namo(vx(sheet,n,tail-16),tail-16); d=math.hypot(b[0]-e[0],b[1]-e[1]); K.paint(lambda c:virve(c,[a]+bez(b,*[tuple((b[0]+(b[0]-e[0])/d*18,b[1]+(b[1]-e[1])/d*18) if q is None else (b[0]+q[0],b[1]+q[1]) for q in z) for z in loose]),sukt=s)); g_=(b[0]+loose[-1][-1][0],b[1]+loose[-1][-1][1]); K.paint(lambda c:kutas(c,g_[0],g_[1],0,8)) if galas else None
    if pries: pries()
    if P0: per_palange(K,P0,P2 or namo(rx,top+6),namo(rx,top+6) if P2 else None); (rysys(K,X) if X else None)
    return K.stick((p,f),k,rx,ry,x,y,rot,flip)

def bangos(K,L,w=1.5,col=(1,.90,.70)): return bruksniai(K,L,w,col)
# ---------- 1. kabliukas: stalas pabėga nuo jos pirštų, kava liejasi
def k1():
    K=namas(Kadras(4.4,154,104)); X=213; hx,hy=281.,305.; P(K,pam3L(),hx,hy,14.5,(305-212)/KP,rot=4,clip=GLASS); stalviete(K,X,X+CUP0,rot=9); P(K,pam3L(),hx,hy,14.5,(305-212)/KP,rot=4,clip=(270,300,331,376)); rem(K); per_palange(K,KNOT(X),(163.2,560)); rysys(K,X)
    pliupsnis(K,259,313,-42,.80); bruksniai(K,[(277,y,277+l,y) for y,l in ((338,11),(343,18))],1.5,(1,.90,.70)); return burbulas(K,"One sip.",352,462,338,150,(700,735),80)
# ---------- 2. vagis: ta pati virvė; pastato krepšį, tada pakimba visu svoriu
@once
def deda():
    """fk_3, apversta (krepšys prie sienos, kaip Going Down); lipdukas perpieštas, kad sakytų YES. – kaip gd_v2.hug()"""
    p,f=fkp(S2+"fk_3.png"); p=p[:,::-1].copy(); q=p[...,:3]; a=p[...,3:]; near=cv2.dilate((a[...,0]<.1).astype(np.uint8),np.ones((11,11),np.uint8))>0; m=np.minimum(q[...,0],q[...,2])-q[...,1]; ex=np.where(near&(m>3*a[...,0]),m-3*a[...,0],0); q[...,0]-=ex; q[...,2]-=ex; p[...,:3]=q
    h,w=p.shape[:2]; p[int(f*(6+312)):int(f*(6+323)),int(f*(6+177-64)):int(f*(6+177-50)),:3]=np.minimum(p[int(f*(6+312)):int(f*(6+323)),int(f*(6+177-64)):int(f*(6+177-50)),:3],72); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.scale(f,f); c.translate(6+177-59.5,6+267); c.rotate(-.07); c.scale(.97,1.03); c.arc(0,0,18.3,0,7); c.set_source_rgb(.96,.94,.90); c.fill(); c.arc(0,0,17,0,7); c.set_source_rgb(.16,.33,.66); c.fill(); c.move_to(0,0); c.arc(0,0,17,-1.45,1.70); c.close_path(); c.set_source_rgb(.82,.17,.20); c.fill(); c.arc(0,0,14,0,7); c.set_source_rgb(.985,.975,.94); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(13.4); e=c.text_extents("YES."); c.move_to(-e.width/2-e.x_bearing,4.7); c.set_source_rgb(*INK); c.show_text("YES."); s.flush(); b=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); p[...,:3]=p[...,:3]*(1-b[...,3:]/255)+b[...,:3]; return p,f
K2=(3.1,45,283)
def k2():
    K=namas(Kadras(*K2)); stalviete(K,213,213+CUP0); rem(K); per_palange(K,KNOT(213),(163.2,470)); rysys(K,213); K.paint(lambda c:virve(c,bez((163.2,468),((162.8,520),(166,560),(150,581.5)),((136,583),(121,579),(117.4,592)),((115.5,640),(119,760),(117,930)))))
    K.paint(lambda c:palange(c,1)); K.stick(deda(),.50,6,6+335.5,119,586.5); return burbulas(K,"Perfetto.",590,560,420,155,tsk(K,186,459),84,"l")
def k2b():
    """krepšys stovi vienas; jis pasitraukia nuo palangės ir pakimba visu svoriu: virvė įsitempia, stalas truktelėtas prie lango"""
    K=namas(Kadras(*K2)); stalviete(K,213,213+CUP0,rot=7); rem(K); bag(K); filipe(K,"virve",16,135,477,236,81.6,472,rot=-13,P0=KNOT(213),X=213,loose=[(None,(-10,40),(-12,62)),((-13,84),(-9,110),(-11,140)),((-12,190),(-9,230),(-11,420))])
    return bangos(K,[(213+x,y,213+x+l,y) for x,y,l in ((62,339,12),(62,344.5,19))]+[(161,354,156,348),(167,352,166,344),(155.5,359.5,149,357)])
# ---------- 3. pirmas traukimas: ji įsikimba į stalo kraštą, jis pakyla per plaštaką
DEL7=([(50,196),(84,196),(84,232),(92.4,250),(92,260),(86,268),(36,268),(36,240),(56,228)],[(194,196),(228,196),(222,228),(242,240),(242,268),(190,268),(184.6,260),(184.4,250),(194,232)])
def traukia(K,X,rot,hx=28,puod=60):
    """pam_traukia: stalas, tada ji: liemuo už stalo, rankos virš jo, pirštai užlenkti už artimojo krašto (y 343)"""
    a=(X+hx,343); f=naujas("pam_traukia"); P(K,f,*a,210,652,k=KT,rot=rot,clip=(213,203,393,326)); stalviete(K,X,None); P(K,pagal(f,TRAUKIA),*a,210,652,k=KT,rot=rot,clip=(213,203,393,376))
    if puod: puodelis(K,X+puod,343)
    return rem(K)
def k3():
    K=namas(Kadras(3.25,62,150)); X=224; bag(K); traukia(K,X,16)
    filipe(K,"virve",14,135,467,236,81.6,472,rot=-13,P0=KNOT(X),X=X,loose=[(None,(-10,40),(-12,62)),((-13,84),(-9,110),(-11,140)),((-12,190),(-9,230),(-11,300))])
    bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,5),(349,8),(355,5))],1.7); return bruksniai(K,[(a,577,a,584) for a in (97,105,113)]+[(125,576,125,581)],1.7)
# ---------- 4. antras traukimas: pasilenkia atgal; jis netenka atramos ir slysta virve žemyn
def k4():
    K=namas(Kadras(2.88,20,148)); X=236; bag(K); traukia(K,X,4)
    filipe(K,"virve_sonas",10,106,520,70,54,455,rot=-11,P0=KNOT(X),X=X,loose=[(None,(-6,40),(-7,62)),((-8,84),(-4,110),(-6,140)),((-6,170),(-4,200),(-6,240))])
    bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,11),(349,18),(355,12))],1.9); return bruksniai(K,[(x,y,x+.28*l,y-l) for x,y,l in ((84,486,30),(96,478,22),(66,500,34))],2.2)
# ---------- 4, 5. Mr. Vale geria savo kavą
def vale_langas(K,sp,y=655): return K.stick(sp,.34,256-7,0,CX[0]+85,y,clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4))       # galva visai uždengia auksines lūpas
CAIN=(117.2,581.)                                                      # Cain palangės išorinis kraštas: antras virvės lūžis, kai jis kabo žemiau
def k5():
    K=namas(Kadras(3.1,37,490),lit=(2,)); bag(K); vale_langas(K,vale("D",14)); x,y=117.2,630
    return filipe(K,"virve_sonas",11,x,y,88,87,480,P0=KNOT(213),P2=CAIN,loose=[(None,(-3,40),(-2,52)),((-1,60),(1.5,68),(0,76))],galas=True)
def k6():
    K=namas(Kadras(3.1,37,490),lit=(2,)); bag(K); K.stick(naujas("vale_geria"),KG,623,0,CX[0]+85,655,clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4)); K.stick(fil("virve_sonas",1),KF,313,0,96,484); K.paint(lambda c:kutas(c,92.6,660.5,-2.6,7.6)); return bruksniai(K,[(x,y,x,y+l) for x,y,l in ((72,622,34),(97,684,44),(120,630,34))],2.4)

# ---------- 7. trečias traukimas: visu kūnu, abiem rankom už stalo krašto
RANKOS7=RANKOS5[:1]+([(134,130),(220,130),(206,160),(192,188),(140,188),(138.6,170)],[(82,172),(112,160),(134,138),(144,138),(141,170),(126,180),(84,190)],[(109.5,199),(113,194.5),(124,186),(132,180),(141,181),(150,185.6),(188,185.4),(212,140),(238,140),(238,162),(214,206),(203,212.2),(170,213),(146,208),(138,213),(128,215),(118,210),(110,204)])
def k7():
    K=namas(Kadras(3.5,92,166)); X=262; f=pam5(); a=(273,339); R=-5; P(K,f,*a,64,190,rot=R,clip=(213,203,393,326)); stalviete(K,X,None); P(K,pagal(f,RANKOS7),*a,64,190,rot=R,clip=(213,324.5,393,376)); rem(K)
    pliupsnis(K,293,232,-160,1.05); puodelis(K,290,254,28,False); bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,16),(349,27),(355,17))],2.)
    K.paint(lambda c:[(c.new_path(),c.move_to(*p),c.curve_to(*q,*d,*e),c.set_source_rgb(1,.90,.70),c.set_line_width(1.5),c.stroke()) for p,q,d,e in (((270,312),(269,299),(271,286),(276,274)),((279,309),(278,300),(280,291),(284,283)))])
    filipe(K,"virve",8,163.4,386,130,130.4,441,P0=KNOT(X),X=X,pries=lambda:bag(K),loose=[(None,(-14,42),(-31,53)),((-43,58),(-46,62),(-46.4,76)),((-47,90),(-45,100),(-46.6,112))],galas=True)
    spinduliai(K,163,380,19,32,-3.0,-1.75,5,2.8); return bruksniai(K,[(a_,540,a_,540+l) for a_,l in ((126,34),(110,26),(98,38))],2.2)
# ---------- 8. paslysta: stalas lekia atgal kartu su ja, puodelis nutupia tuščias
RANKA3=[(0,140),(84,140),(104,128),(70,126),(66,60),(90,20),(160,16),(220,40),(222,142),(190,152),(150,158),(134,167),(128,169.5),(104,191),(70,214),(0,222)]
@once
def pam8():
    """ta pati ištiesta ranka; ten, kur krūtinė remiasi į stalą, uždarytas kontūras"""
    p,f=pagal(pam3L(),[RANKA3]); q=np.ascontiguousarray(p).astype(np.float32); m=np.zeros(q.shape[:2],np.float32); cv2.polylines(m,[np.int32([(x*f,y*f) for x,y in ((131,167.6),(150,157.4),(190,151.4),(214,144))])],False,1.,int(2.2*f),cv2.LINE_AA); a=(cv2.GaussianBlur(m,(0,0),.8)*(cv2.dilate((q[...,3]>.5).astype(np.uint8),np.ones((5,5),np.uint8))))[...,None]; q[...,:3]=q[...,:3]*(1-a)+np.float32((18,14,24))*a; q[...,3:]=np.maximum(q[...,3:],a); return q,f
def k8():
    K=namas(Kadras(2.78,7,196)); X=209; bag(K); f=pam3L(); a=(237,337); R=-25; W=(205,203,393,376); P(K,f,*a,31,200,rot=R,clip=(213,203,393,326)); K.stick(stalas(),K5,1.5,0,X,RY[0]+(790-322)*K5,clip=W); K.paint(lambda c:(c.rectangle(205,203,188,173.5),c.clip(),mazgas(c,X)))
    P(K,pam8(),*a,31,200,rot=R,clip=(213,203,393,376)); puodelis(K,CUP1,331,0,False); rem(K); bangos(K,[(347+d,y,347+d+l,y) for y,d,l in ((268,-4,38),(276,6,34),(284,13,24))]+[(300,y,300+l,y) for y,l in ((352,46),(357,30))]+[(374+d,299-abs(d)*.1,374+d*1.25,291) for d in (-9,0,9)],1.7)
    filipe(K,"virve_sonas",6,102,500,89,88.6,450,rot=-17,P0=KNOT(X),X=X,loose=[(None,(-11,40),(-10,56)),((-9,70),(-5,82),(-8,96))],galas=True); spinduliai(K,206,338,12,24,2.5,4.6,7,2.6)
    return bruksniai(K,[(x,y,x,y-l) for x,y,l in ((48,484,34),(70,472,44))],2.3)
# ---------- 9. randa MAZGĄ: virvė pririšta prie jos stalo
def k9():
    K=namas(Kadras(4.4,158,145)); X=216; a=(262,324); P(K,pam(13),*a,138,236,rot=9,clip=(213,203,393,376)); stalviete(K,X,CUP1,cy=331,pilnas=False); rem(K); per_palange(K,KNOT(X),(157,600)); rysys(K,X)
    return bangos(K,[(226+14*math.cos(v),370+13*math.sin(v),226+25*math.cos(v),370+21*math.sin(v)) for v in (.75,1.2,1.65,2.1,2.55)],2.)
# ---------- 10. „Basta!“: ji žiūri per langą palei virvę
mix_=lambda a,b,u:a+(b-a)*u
def k10(x=131,y=438,rot=-13,fonas_=None,bub=None,galas=None):
    """filipe_basta: delnas į jos pusę. Jo piešta virvė (plonesnė) visa uždengta mūsų virve ta pačia ašimi, todėl storis, spalva ir kontūras vienodi virš ir po kumščiu"""
    K=fonas_() if fonas_ else namas(Kadras(3.7,24,152)); X=216; bag(K); a=(273,324); P(K,pam(15),*a,138,236,rot=7,clip=(213,203,393,376)); stalviete(K,X,None); rem(K); p,f=naujas("filipe_basta"); p=p.copy(); p[:281,150:208]=0
    Z=lambda u,v:(x+sukis((u-178.5)*KB,(v-330)*KB,rot)[0],y+sukis((u-178.5)*KB,(v-330)*KB,rot)[1]); L=[Z(*q) for q in VIRVEB]; e=L[-1]; y9=galas or e[1]+18; L+=bez(e,((e[0]+2,mix_(e[1],y9,.3)),(e[0]+1,mix_(e[1],y9,.7)),(e[0]-2,y9)))[1:]
    per_palange(K,KNOT(X),Z(178.5,330)); rysys(K,X); K.paint(lambda c:(virve(c,L),kutas(c,*L[-1],0,8))); K.stick((p,f),KB,178.5,330,x,y,rot); o=K.im.copy(); K.paint(lambda c:virve(c,L))
    m=Kadras(K.S,K.x0,K.y0); w=p.copy(); w[:]=0; g=np.zeros(p.shape[:2],np.uint8); [cv2.fillPoly(g,[np.int32(q)],1) for q in ([(110,270),(240,270),(240,396),(110,396)],[(100,1842),(262,1842),(262,1990),(214,2030),(196,2037),(100,2050)])]; w[...,:3]=255*(g*p[...,3])[...,None]; w[...,3]=g*p[...,3]; m.stick((w,1.),KB,178.5,330,x,y,rot); t=m.im[...,:1]/255; K.im=K.im*(1-t)+o*t       # kumštis ir batas lieka virš virvės
    return K if not bub else burbulas(K,"Basta!",*bub,tsk(K,*Z(462,764)),82,"b")
# ---------- 11, 12. tie patys kadrai kaip „Going Down“ 0,0 ir 0,5 s (pataisymai_4c.py)
def gd(t):
    import subprocess,tempfile; d=tempfile.mkdtemp(); q=d+"/a.png"; subprocess.run([sys.executable,"-B","-c","import sys;sys.path.insert(0,'%sserijos/s3/v6');sys.argv=['x'];import pataisymai_4f as C,cv2;cv2.imwrite('%s',C.G.frame(int(round(%f*30))))"%(A,q,t)],check=True,cwd=d); K=Kadras(1,0,0); K.im=cv2.imread(q).astype(np.float32); os.remove(q); os.rmdir(d); return K
def k11(): return burbulas(gd(0.),"Okay.",40,470,262,140,(318,868),80)
def k12(): return gd(.50)
# ---------- 13. jis sustingęs ore; ji pakelia puodelį ir apverčia: vienas lašas
def k13():
    K=namas(Kadras(3.25,57,144)); X=216; bag(K); P(K,pam(16),322,324,138,228,clip=(213,203,393,376)); stalviete(K,X,None); rem(K); R=bez((225,366),((216,362),(216,350),(224,345)),((229,342),(236,345),(245,342))); K.paint(lambda c:(kutas(c,*R[-1],8,-1.5),virve(c,R))); rysys(K,X)
    lasai(K,[(296.5,323,3.3,0)]); p,f=fil("krenta",2); p=p.copy(); p[:int(98*f)]=0; c0=np.where(cell("krenta",2)[100:112,:,3].mean(0)>.4)[0].mean(); return K.stick((p,f),.43,c0,98,112,318)
KADRAI=[("01",k1,0.0,"„One sip.“","Stalas pabėga nuo jos pirštų, kava liejasi. Prie stalo pririšta virvė."),
 ("02",k2,1.3,"„Perfetto.“","Ta pačia virve jis nusileido iki Caino. Pastato krepšį."),
 ("02b",k2b,2.2,"PAKIMBA","Tas pats kadras: pakimba visu svoriu, stalas trūkteli prie lango."),
 ("03",k3,3.1,"PIRMAS TRAUKIMAS","Ji įsikimba į stalą. Jis pakyla per plaštaką."),
 ("04",k4,4.3,"ANTRAS TRAUKIMAS","Atsilošia. Jis netenka atramos ir slysta žemyn."),
 ("05",k5,5.5,"VALE","Nuslydo iki Vale. Vale turi savo kavos."),
 ("06",k6,6.8,"GURKŠNIS","Vale užsimerkia. Vagis išlekia aukštyn."),
 ("07",k7,7.6,"TREČIAS, VISU KŪNU","Jis trenkiasi po jos palange. Visa kava ore."),
 ("08",k8,9.2,"PASLYDO","Stalas nusitempia ją kartu. Puodelis nutupia tuščias."),
 ("09",k9,10.5,"RANDA MAZGĄ","Virvė pririšta prie jos stalo ir eina pro langą."),
 ("10",k10,11.9,"„Basta!“","Ji pažiūri palei virvę. Jis prašo liautis."),
 ("11",k11,13.5,"„Okay.“","Virvė tebėra pririšta. Ji paima žirkles."),
 ("12",k12,14.8,"ČIKŠT","Trumpas galas lieka prie stalo."),
 ("13",k13,15.6,"TUŠČIAS","Jis sustingęs ore. Ji apverčia puodelį: vienas lašas.")]
PABAIGA=18.4
def lapas(w=450,g=16,top=96,cap=112):
    """One_Sip_kadrai_v4.png iš st/: šeši eilėje, numeris, sekundė, replika (toks pat kaip Not_Mine_kadrai_v2.png)"""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s); h=w*16//9; n=len(KADRAI); S=Image.new("RGB",(g+7*(w+g),top+(n+6)//7*(h+cap+g)),"white"); d=ImageDraw.Draw(S); J=(28,24,26)
    d.text((g,24),"3 serija „One Sip“, kadrai v4",font=F(40),fill=J); d.text((S.width-g,36),"13 kadrų (2-as dviejų fazių), filmas apie %s s"%(("%.1f"%PABAIGA).replace(".",",")),font=F(26,False),fill=(90,86,88),anchor="ra")
    for i,(nr,_,s,l,t) in enumerate(KADRAI):
        x=g+i%7*(w+g); y=top+i//7*(h+cap+g); d.text((x,y),nr.lstrip("0"),font=F(30),fill=(196,30,38)); d.text((x+62,y+6),("%.1f s"%s).replace(".",","),font=F(23,False),fill=(90,86,88)); d.text((x+w,y+5),l,font=F(24),fill=J,anchor="ra"); L=[""]
        for q in t.split():
            if d.textlength(L[-1]+" "+q,font=F(20,False))>w: L.append("")
            L[-1]=(L[-1]+" "+q).strip()
        assert len(L)<3,t
        for j,q in enumerate(L): d.text((x,y+44+j*26),q,font=F(20,False),fill=J)
        S.paste(Image.open(ME3+"st/%s.png"%nr).convert("RGB").resize((w,h),Image.LANCZOS),(x,y+cap-8))
    S.save(ME3+"One_Sip_kadrai_v4.png"); print(S.size)
def main():
    os.makedirs(ME3+"st",exist_ok=True); N=[a for a in ARGS if a!="lapas"]
    for nr,f,*_ in KADRAI:
        if nr in N or not ARGS: cv2.imwrite(ME3+"st/%s.png"%nr,f().out()); svarus()
    if "lapas" in ARGS or not ARGS: lapas()
if __name__=="__main__": main()
