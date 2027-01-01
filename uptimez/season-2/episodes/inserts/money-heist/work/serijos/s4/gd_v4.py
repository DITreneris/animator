"""Going Down, kadrai v4: fizika po audito (1 sausio, 20:56). Viena virvė, du galai; krepšys stovi ant Cain palangės nuo pradžios; storos palangės; vagis nuo kapoto nedingsta."""
import sys; A4=sys.argv[1:]; sys.argv=["x"]
from gd_v3 import *; import gd_v3 as K3
_st,_pt=K3._st,K3._pt; ROPEC=(.66,.49,.29)
# ---------- sills thick enough to sit on; Vale's in three states
def sill(im,j,state="ok"):
    y=SL(j)
    def f(c):
        c.save()
        if state!="ok": c.translate(207,y+4); c.rotate(-np.radians({"crack":9,"broken":62}[state])); c.translate(-207,-y-4)
        c.rectangle(122,y,86,17); fill(c,(.55,.63,.78),5); c.rectangle(126,y+11,78,4); c.set_source_rgb(.38,.45,.60); c.fill()
        if state=="crack": c.move_to(186,y-2); c.line_to(179,y+5); c.line_to(189,y+9); c.line_to(181,y+19); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()
    return _pt(im,f)
def sills(im,vale="ok"):
    for j in (1,2,3,4): im=sill(im,j,vale if j==2 else "ok")
    return im
BAGX=176
def bagon(im,x=BAGX,rot=0,y=None): return _st(im,b.bagl(),.076,630,840,x,(y or SL(1)+2),rot)
def sit(im,n,x,y,frac=.62,k=.45,rot=0): p=hug() if n==118 else g(n); h,w=p.shape[:2]; return _st(im,p,k,w*.45,h*frac,x,y,rot)
# ---------- Pam: cuts between her fist and the window
def pam2(n):
    S=cv2.imread(ME4+"lapas/Pam_kerpa_2b.png").astype(np.float32); s=S[:,:640] if n==1 else S[:,870:1400]; B,G,R=s[...,0],s[...,1],s[...,2]; m=np.minimum(B,R)-G; al=1-np.clip((m-105)/110,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((5,5),np.uint8)),(0,0),.7); return np.dstack([s*al[...,None],al]).astype(np.float32)
def pamshot(n,loose=0):
    a=cv2.imread("/home/claude/ag/heist/namas/H/dekor/Aukstas_5.png")[62:62+560,70:70+315]; im=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.82; p=pam2(n); k=1.98; im=_st(im,p,k,375 if n==1 else 275,160,600,420,z=1)
    if loose:                                               # the long end, already on its way out of the window
        def f(c):
            P=[(-30,1300),(20,1290),(70,1330),(86,1420)]
            for w,col in ((52,INK),(38,(.72,.58,.38))): c.set_line_cap(0); c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
            c.set_line_cap(1); fray(c,86,1418,6,46,13)
        im=_pt(im,f,1)
    return _pt(im,lambda c:(c.rectangle(-20,1560,1120,60),fill(c,(.90,.55,.25),9),c.rectangle(-20,1620,1120,400),fill(c,(.50,.26,.14),9)),1).clip(0,255).astype(np.uint8)
def pamwin(im,act=True):
    """the same Pam, small, in her window: scissors in the same hand, the short end in her fist"""
    o=im.copy(); im=_st(im.copy(),pam2(2),.215,275,160,CX[0]+82,RY[0]+30); im=b.front(im,0,0,b.rm(0,0,b.DESK)); im=b.cup(im,CX[0]+146,b_(0)-52); s=win(im,0,0); q=im[s] if act else im[s]*.50+SHADE*.16; im=o; im[s]=q; return im
# ---------- the outside
def rp(c,P,w=6):
    for ww,col in ((w+5,INK),(w,ROPEC)): c.move_to(*P[0]); [c.curve_to(*P[i],*P[i+1],*P[i+2]) for i in range(1,len(P)-2,3)]; c.set_source_rgb(*col); c.set_line_width(ww); c.stroke()
def fray(c,x,y,dx,dy,w=3.2):
    E=[(x+dx+e*abs(dy)*.5,y+dy+e*abs(dx)*.5) for e in (-1,-.35,.35,1)]
    for ww,col in ((w+3,INK),(w,ROPEC)): [(c.move_to(x,y),c.line_to(*e),c.set_source_rgb(*col),c.set_line_width(ww),c.stroke()) for e in E]
def cutcell(sheet,n,y0):
    """a hanging pose with only its own rope: everything above y0 of the cell is gone"""
    p=b.cell(sheet,n).copy(); p[:y0]=0; return p
def hang(im,sheet,n,y0,x,y,k=.43):
    p=cutcell(sheet,n,y0); c=np.where(p[y0+2:y0+14,:,3].mean(0)>.4)[0]; rx=c.mean(); im=_st(im,p,k,rx,y0,x,y); return _pt(im,lambda c_:fray(c_,x,y+1,0,-11))
PV=["c:109,200","vale"]
def H(lit,act,ppl=(),vale="ok",pam=None,**kw): im=sills(house(lit,act,list(ppl),sill="ok",**kw),vale); im=pamwin(im,(0,0) in act) if pam is None else im; return im
def q3(): im=bagon(H(P0,{(0,0)},["vale"])); return cam(hang(im,"krenta",2,98,112,400),0,560,CWD)
def q4(): im=bagon(H(P0,{(0,0)},["vale"])); return cam(hang(im,"virve",14,36,104,392,.45),0,570,CWD)
def q5(): im=bagon(H(P0,{(0,0)},["vale"])); return cam(lines(put(im,501,98,640,.47),[(40,470,50),(160,470,45)]),0,590,CWD)
def grip(im,n,x0,dy=0,rot=0):
    o=im.copy(); p=g(n); h,w=p.shape[:2]; foot={401:357,402:357,403:369}.get(n,h); im=_st(im.copy(),p,.50,300,foot,x0+150,b_(1)-4+dy,rot); s=(slice((b_(1)-1)*Z,(b_(1)+120)*Z),slice(228*Z,420*Z)); im[s]=o[s]; return bagon(im)
def hw(act=True): return H(P1,{(0,1)},["vale"])
def q6(): return cam(grip(hw(),401,82),0,640,CWD)
def q7(): return cam(grip(hw(),402,68,rot=-7),0,620,CWD,[("Vote Cain!",590,270,470,175,92,(250,448))])
def q8(): return cam(grip(hw(),403,72,rot=15),0,620,CWD,[("Vote Cain!",590,270,470,175,92,(191,455))])
def q9(): im=grip(hw(),405,142); return cam(lines(put(im,404,86,760,.50),[(40,600,50),(140,610,45)]),0,660,CWD)
def q10(): im=bagon(H(P2,{(0,2),(1,2)},PV)); return cam(sit(im,502,160,SL(2)+2),0,800,560,[("Safe?",60,420,330,170,92,(152,706))])
def q11(): im=bagon(H(P2,{(1,2)},PV,"crack")); return cam(sit(im,502,158,SL(2)+9,rot=-5),0,800,560,[("Obviously.",500,430,500,175,92,(470,722))])
def q12(): im=bagon(H(P2,{(1,2)},PV,"broken")); return cam(lines(put(im,503,104,960,.46),[(50,770,60),(96,752,80),(140,772,55)]),0,850,620)
def det(n,tv,act={(0,3),(1,3),(2,3)},k=.345,lit=P3): im=H(lit,act,PV,"broken"); im=mus(b.ppl("tv",im,tv),n,k=k); return bagon(smash(im))
def q13(): im=det(211,b.tv_pic(None),lit=P2|{(0,3),(1,3),(2,3)}); return cam(shards(put(im,301,132,1016,.49),172,930,74),0,960,CWD)
def q14(): im=det(211,b.tv_pic(None)); return cam(shards(put(im,504,172,SL(3)+4,.47),150,SL(3)+60,36,6,2),0,960,CWD)
def q15(): im=det(213,vol(b.tv_pic(None))); return cam(im,590,960,390)
def q16(): im=det(214,b.tv_pic(g(304))); return cam(put(im,304,166,SL(3)+2,.45),380,985,720)
def q17(): im=det(215,b.tv_pic(g(304)),k=.36); return cam(im,590,960,390)
def q18(): im=det(216,b.tv_pic(None)); return cam(lines(put(im,115,104,1210,.44),[(54,1010,60),(96,992,80),(140,1012,55)]),380,1000,720)
def o4(n,x,act={(0,4)}): return otto(det(217,b.tv_pic(None),act,lit=P4),n,x)
def q19(): return cam(put(o4(222,92),302,164,SL(4)+2,.45),0,1190,500)
def q20(): return cam(put(o4(225,70),305,160,SL(4)+2,.45),0,1190,500,[("Open wide!",470,300,540,180,96,(262,1092))])
def q21():
    im=o4(227,84); im=_pt(im,lambda c:(c.set_dash([9,11]),c.move_to(168,1216),c.curve_to(150,1060,112,1050,100,1110),c.set_source_rgba(1,1,1,.8),c.set_line_width(5),c.stroke(),c.set_dash([])))
    return cam(put(im,306,92,1232,.46,rot=-8),0,1190,500)
EV=["don","robot","boy","vale","pat"]
def full4(act,cain="c:109,200",suz=False,ot=228,m=217,top="open",squash=0,bagp=True):
    im=house(ALL,act,EV+([cain] if cain else [])+(["suzan"] if suz else []),sill="ok",car="dent",top=top); im=sills(im,"broken"); im=pamwin(im,(0,0) in act); im=otto(im,ot,84); im=mus(b.ppl("tv",im,b.tv_pic(None)),m) if m else b.ppl("tv",im,b.tv_pic(None))
    for w in ((0,4),(1,3),(2,3)):
        if w not in act: s=win(im,*w,1); im[s]=im[s]*.50+SHADE*.16
    im=smash(im); return bagon(im) if bagp else im
def seat(im,n): return sit(im,n,HX+4,HY+8,.64,.50)
def dust(im,x,y): return _pt(im,lambda c:[(c.arc(x+d,y+e,r,0,7),fill(c,(.93,.94,.98),4)) for d,e,r in ((-92,20,17),(-112,2,12),(104,10,18),(128,-8,12),(-70,34,11),(84,30,12))])
def q22(): im=o4(227,84); im2=house(P4,{(0,4)},PV,car="dent"); y=int(1290*Z); im[y:]=im2[y:]; im=b.burst(dust(im,HX,HY),HX,1372,135,205,11); return cam(put(im,508,HX+6,HY+32,.52),0,1300,CWD)
def q23(): im=full4(ALL); return cam(seat(im,505),540,960,1080)
def leaf(im,x0):
    """Cain's window on its way shut: the leaf seen narrower and narrower"""
    return _pt(im,lambda c:(c.move_to(x0,RY[1]+30),c.line_to(207,RY[1]+14),c.line_to(207,b_(1)-22),c.line_to(x0,b_(1)-12),c.close_path(),fill(c,(.55,.34,.22),5),c.move_to(x0+7,RY[1]+42),c.line_to(200,RY[1]+30),c.line_to(200,b_(1)-34),c.line_to(x0+7,b_(1)-26),c.close_path(),fill(c,(.36,.52,.75),3)))
def q24():
    im=full4({(0,1)},cain=None,top="shut",bagp=False); im=leaf(bagon(im,140,-16,SL(1)+6),166); o=im.copy(); im=_st(im.copy(),g(406),.50,0,368,190,b_(1)-4); s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); im[s]=o[s]
    im=_pt(im,lambda c:([(c.move_to(x,y),c.line_to(x-14,y-6)) for x,y in ((92,530),(84,552),(90,574))],c.set_source_rgb(1,1,1),c.set_line_width(5),c.stroke())); return cam(im,0,600,CWD)
def q25():
    im=full4({(0,1)},cain=None,top="shut",bagp=False); im=inw(im,407,196); im=_st(im,b.bagl(),.082,630,600,98,650,-26); return cam(lines(im,[(70,600,50),(100,588,60),(130,602,45)]),0,620,CWD)
def inw(im,n,x):
    o=im.copy(); p=g(n); q=_st(im.copy(),p,.465,0,p.shape[0],x,b_(1)-4); o[win(o,0,1)]=q[win(o,0,1)]; return o
def q26(): im=full4({(0,1),(2,1)},cain="cain:o",top="shut",suz=True,bagp=False); im=seat(im,506); im=_st(im,b.bagl(),.090,630,600,112,1130,-14); return cam(lines(im,[(76,1060,200),(112,1040,260),(150,1062,190)]),330,1010,830)
def q27(): im=full4({(0,4)},cain="cain:o",top="shut",suz=True,bagp=False); im=seat(im,507); return cam(_pt(im,lambda c:([(c.move_to(x,y),c.line_to(x+dx,y+dy)) for x,y,dx,dy in ((52,1372,-20,-14),(60,1340,-16,-22),(196,1346,18,-18),(204,1376,22,-8))],c.set_source_rgb(1,1,1),c.set_line_width(6),c.stroke())),0,1310,400)
def q28(): im=full4({(0,4)},cain="cain:o",top="shut",suz=True,bagp=False); return cam(seat(im,118),0,1310,400,[("Perfetto.",440,560,500,190,104,(131,1342))])
@b.once
def lupa(i):
    """Tomas' clip: Mr. Mustard walks with his magnifying glass; the green is gone, the glass stays"""
    a=cv2.imread(ME4+"mustard/w_%03d.png"%i).astype(np.float32); B,G,R=a[...,0],a[...,1],a[...,2]; d=G-np.maximum(R,B); al=1-np.clip((d-18)/40,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.7); n,l,s,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); k=1+int(np.argmax(s[1:,4])); al*=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3),np.uint8)); c=a.copy(); c[...,1]=np.minimum(G,np.maximum(R,B)+6); x,y,w,h=s[k][:4]; return np.dstack([c*al[...,None],al])[y:y+h,x:x+w].astype(np.float32)
def q29():
    im=full4({(0,1),(1,3),(1,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False); p=lupa(30); im=_st(im,p,172/p.shape[0],p.shape[1]/2,p.shape[0],628,1356); im=seat(im,118); im=_st(im,RUBY0(5),.37,463,1780,842,1925); cm=b.camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA); im=_st(im,cm,.50,0,1016,-4,2000)
    q=cv2.resize(im.clip(0,255),(1080,1920),interpolation=cv2.INTER_AREA); return _pt(q,b.bub(["Nothing ever","happens here."],470,850,470,170,(842,1322),((800,1017),(862,1017)),66),1).clip(0,255).astype(np.uint8)
S4=[(lambda:pamshot(1),"viena virve, itempta"),(lambda:pamshot(2,1),"du galai: trumpas lieka jai"),(q3,"ilgasis galas jo rankose"),(q4,"supranta"),(q5,"krinta kartu su virve"),(q6,"Cain sugauna: kabo visu svoriu"),(q7,"aukstyn"),(q8,"zemyn"),(q9,"paleidzia ir sypsosi"),(q10,"ar saugu?"),(q11,"palange ivyra"),(q12,"nuluzta"),(q13,"isdauzia langa"),(q14,"isikimba i rema"),(q15,"tyrejas pasigarsina"),(q16,"ta pati poza ekrane"),(q17,"tai jis!"),(q18,"per velai"),(q19,"Otto pastebi sveti"),(q20,"Open wide!"),(q21,"soka pats"),(q22,"smugis i kapota"),(q23,"uzsidega namas"),(q24,"Cain uzdaro langa, rama stumia krepsi"),(q25,"krepsys nukrito, per velai"),(q26,"jis tiesia rankas"),(q27,"pagavo"),(q28,"Perfetto."),(q29,"Mr. Mustard iesko ikalciu")]
if __name__=="__main__":
    os.makedirs(ME4+"st4",exist_ok=True)
    for i,(f,n) in enumerate(S4,1):
        if not A4 or str(i) in A4: cv2.imwrite(ME4+"st4/%02d.png"%i,f())
    T=[]
    for i,(f,n) in enumerate(S4,1): a=cv2.resize(cv2.imread(ME4+"st4/%02d.png"%i),(450,800),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,46,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%d  %s"%(i,n),(10,32),0,.66,(25,25,25),2,cv2.LINE_AA); T.append(a)
    T+=[T[0]*0+255]*(-len(T)%6); cv2.imwrite(ME4+"Going_Down_kadrai_v4.png",np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
