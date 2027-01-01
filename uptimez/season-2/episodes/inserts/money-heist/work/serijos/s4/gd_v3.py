"""Going Down, kadrai v3: virvė iš mūsų animuoto lapo „krenta“, Pam atskirai, langas pas tyrėją, Otto visu ūgiu.  . /tmp/cv/env.sh; python3 kadrai_v3.py [nr ...]"""
import sys; A_=sys.argv[1:]; sys.argv=["x"]
from gd_v2 import *; import gd_v2 as K2; _st,_pt=K2._st,K2._pt

KF=.435                                                      # Filipe: 386 px standing = 168
def cellat(im,n,x,y,k=.43,rot=0):
    """a pose of the animated sheet „krenta“, its middle on x,y"""
    p=b.cell("krenta",n); return _st(im,p,k,*b.mid_(p),x,y,rot)
# ---------- Pam, her own shot
def pam(n):
    S=cv2.imread(ME4+"lapas/Pam_kerpa_3.png").astype(np.float32); s=S[:,(0,509,1035)[n-1]:(509,992,1528)[n-1]]; B,G,R=s[...,0],s[...,1],s[...,2]; m=np.minimum(B,R)-G; al=1-np.clip((m-105)/110,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((5,5),np.uint8)),(0,0),.7)
    e=cv2.erode((al>.98).astype(np.uint8),np.ones((7,7),np.uint8))==0; c=s.copy(); h=e&(m>60)&~((R<175)&(B>110)&(G>45))
    for k in (0,2): c[...,k]=np.where(h,np.minimum(c[...,k],c[...,1]+30),c[...,k])
    return np.dstack([c*al[...,None],al]).astype(np.float32)
def pamshot(n):
    a=cv2.imread("/home/claude/ag/heist/namas/H/dekor/Aukstas_5.png")[62:62+560,70:70+315]; im=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.82; p=pam(n); h,w=p.shape[:2]; k=1080/508
    im=_st(im,p,k,0 if n==1 else 0,222,(0,54)[n-1],420,z=1)
    def desk(c):
        c.rectangle(-20,1560,1120,60); fill(c,(.90,.55,.25),9); c.rectangle(-20,1620,1120,400); fill(c,(.50,.26,.14),9)
        for y in (1548,1570,1592): c.move_to(850,y+10); c.line_to(980,y-8); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke(); c.move_to(850,y+10); c.line_to(980,y-8); c.set_source_rgb(.70,.56,.36); c.set_line_width(18); c.stroke()
    return _pt(im,desk,1).clip(0,255).astype(np.uint8)
# ---------- Mr. Mustard in his chair; Otto on his own legs
def mus(im,n,x=None,y=None,k=.345):
    o=im.copy(); X,Y=b.ch(748,492); p=g(n); h,w=p.shape[:2]; sx={211:.34,212:.42,213:.36,214:.42,215:.40,216:.50,217:.42,218:.38}[n]; im=_st(im.copy(),p,k,w*sx,h*(.70 if n not in(211,218) else .62),X-4,Y+4); im=b.front(im,1,3,[b.ch(*q) for q in ((594,452),(700,452),(728,470),(737,500),(737,612),(600,612))]) if n not in (215,216) else im; o[win(im,1,3)]=im[win(im,1,3)]; return o
def otto(im,n,x=78,k=.455,out=False):
    o=im.copy(); p=g(n); h,w=p.shape[:2]; im=_st(im.copy(),p,k,w*.55,h,CX[0]+x,b_(4)-5); s=win(im,0,4)
    if out: s=(slice((SL(4)-150)*Z,SL(4)*Z),slice(120*Z,(CX[0]+WW)*Z)); 
    o[s]=im[s]; return o
def smash(im,y=None):
    """the glass of the detective's open window is gone: a hole with teeth"""
    P=[(158,892),(195,885),(195,1009),(158,1013)]; T=[(158,892),(195,885),(195,912),(183,930),(195,944),(187,965),(195,982),(195,1009),(180,998),(171,1012),(158,1013),(158,985),(168,968),(158,952),(170,934),(158,915)]
    def f(c):
        c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.set_source_rgb(.10,.16,.36); c.fill()
        for tri in (((158,892),(182,888),(160,922)),((195,885),(195,925),(184,889)),((158,1013),(158,978),(172,1011)),((195,1009),(195,975),(180,1010)),((158,940),(167,950),(158,962)),((195,938),(187,950),(195,960))): c.move_to(*tri[0]); c.line_to(*tri[1]); c.line_to(*tri[2]); c.close_path(); c.set_source_rgb(.62,.80,.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
    return _pt(im,f)
def shards(im,x,y,r,n=13,seed=4):
    R=np.random.default_rng(seed)
    def f(c):
        for i in range(n): a=2*np.pi*i/n+R.random()*.4; d=r*(.55+.6*R.random()); s=7+9*R.random(); q=R.random()*6.28; X,Y=x+d*np.cos(a),y+d*np.sin(a); c.new_path(); [c.line_to(X+s*np.cos(q+t),Y+s*np.sin(q+t)*(1.5 if t==0 else .8)) for t in (0,2.3,4.2)]; c.close_path(); c.set_source_rgb(.72,.88,1.); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
    return _pt(im,f)
def crack(im): y=SL(2); return _pt(im,lambda c:([(c.move_to(x,y+1),c.line_to(x-5,y+7),c.line_to(x+4,y+11),c.line_to(x-2,y+16)) for x in (184,196)],c.set_source_rgb(*INK),c.set_line_width(3.5),c.stroke()))
def vol(t):
    """the volume going up on his television"""
    return _pt(t.copy(),lambda c:([(c.rectangle(190+i*30,330-i*9,20,40+i*9),c.set_source_rgb(*((.35,.95,.45) if i<9 else (.5,.5,.5))),c.fill()) for i in range(10)]),1)
def rope_from(im,x,y1):
    """the rope over Pam's sill, tight, down to x,y1"""
    return b.through(im,_pt(im,lambda c:b.rope(c,[(CX[0]+30,b_(0)-44),(CX[0]-14,b_(0)-26),(190,b_(0)-20),(x+2,b_(0)-12),(x,b_(0)+10),(x,y1)],8)),0,0) if 0 else _pt(im,lambda c:b.rope(c,[(206,b_(0)-15),(x+4,b_(0)-15),(x,b_(0)),(x,y1)],8))
RX=150
def rcell(im,n,y,k=.43):
    """pose n of „krenta“ hanging so that its own rope is on x=RX; the sheet's rope starts at the cell's top"""
    p=b.cell("krenta",n); al=p[4:60,:,3].mean(0); c=np.where(al>.3)[0]; rx=c.mean() if len(c) else p.shape[1]/2; return _st(im,p,k,rx,0,RX,y)
V3=["pam:15","vale"]; PV=["c:109,200","vale","pam:15"]
def n3(): im=house(P0,{(0,0)},["pam:12","vale"]); im=rope_from(im,RX,b_(0)+22); im=rcell(im,1,b_(0)+16); im=_pt(im,lambda c:b.rope(c,[(RX,b_(0)+205),(RX+2,b_(0)+232)],8)); return cam(bag(im,RX+2,b_(0)+236,0,.075),0,540,CWD)
def n4(): im=house(P0,{(0,0)},["pam:12","vale"]); im=rope_from(im,RX,b_(0)+30); return cam(cellat(bag(im),3,104,508),0,580,CWD)
def n5(): im=house(P1,{(0,1)},V3); im=lean(bag(rope_from(im,RX,b_(0)+26)),102,0,164); return cam(put(im,101,94,596,.50),0,600,NW)
def pair(im,n,px,x,dy,rot):
    o=im.copy(); p=g(n); h=p.shape[0]; im=_st(im.copy(),p,.50,px,h,x,b_(1)-4+dy,rot); s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(228*Z,420*Z)); im[s]=o[s]; return im
def n6(): im=house(P1,{(0,1)},V3); return cam(pair(bag(rope_from(im,RX,b_(0)+26)),103,150,178,-4,-7),0,600,CWD,[("Vote Cain!",590,300,470,175,92,(262,452))])
def n7(): im=house(P1,{(0,1)},V3); return cam(pair(bag(rope_from(im,RX,b_(0)+26)),105,138,178,0,5),0,600,CWD,[("Vote Cain!",590,300,470,175,92,(250,468))])
def n8(): im=house(P1,{(0,1)},V3); im=lean(bag(rope_from(im,RX,b_(0)+26)),107,0,160); return cam(cellat(im,5,92,560),0,640,CWD)
def n9(): im=house(P2,{(1,2),(0,2)},PV); return cam(put(bag(im),113,178,SL(2)+52,.44),0,790,NW,[("Safe?",60,450,330,170,92,(150,706))])
def n10(): im=crack(house(P2,{(1,2)},PV)); return cam(put(bag(im),113,176,SL(2)+56,.44),0,790,NW,[("Obviously.",430,440,540,175,92,(470,722))])
def n11(): im=house(P2|{(0,3),(1,3),(2,3)},{(0,3),(1,3),(2,3)},PV,sill="broken"); im=mus(b.ppl("tv",im,b.tv_pic(None)),211); im=smash(im); im=put(im,301,136,1016,.47); return cam(shards(bag(im),172,930,74),0,960,470)
def n12(): im=house(P3,{(0,3),(1,3),(2,3)},PV,sill="broken"); im=mus(b.ppl("tv",im,vol(b.tv_pic(None))),213); im=smash(im); return cam(shards(put(bag(im),302,172,SL(3)+2,KF),160,SL(3)+70,40,6,2),590,960,390)
def n13(): im=house(P3,{(0,3),(1,3),(2,3)},PV,sill="broken"); im=mus(b.ppl("tv",im,b.tv_pic(g(304))),214); im=smash(im); return cam(put(bag(im),304,172,SL(3)+2,KF),380,985,720)
def n14(): im=house(P3,{(1,3),(2,3)},PV,sill="broken"); im=mus(b.ppl("tv",im,b.tv_pic(g(303))),215,k=.36); return cam(im,590,960,390)
def n15(): im=house(P3,{(0,3),(1,3),(2,3)},PV,sill="broken"); im=mus(b.ppl("tv",im,b.tv_pic(None)),216); im=smash(im); return cam(lines(put(bag(im),305,112,1205,KF,rot=-24),[(66,1000,60),(104,985,80),(146,1002,55)]),380,1010,720)
O4=PV
def base4(act={(0,4)},car="ok",lit=P4,top="open"): im=house(lit,act,PV,sill="broken",car=car,top=top); im=mus(b.ppl("tv",im,b.tv_pic(None)),217) if 0 else im; return smash(im)
def n16(): im=otto(base4(),222,92); return cam(put(bag(im),302,172,SL(4)+2,KF),0,1200,500)
def n17(): im=otto(base4(),225,70); return cam(put(bag(im),305,166,SL(4)+2,KF),0,1200,500,[("Open wide!",470,330,540,180,96,(262,1092))])
def n18(): im=otto(base4(),227,84); return cam(lines(put(bag(im),306,96,1180,.46,rot=-8),[(70,1252,40),(96,1262,44),(122,1252,40)]),0,1200,500)
EVERY=["don","robot","boy","vale","pat","pam:14"]
def full(act,car="dent",top="open",cain="c:109,200",ot=228,m=217,suz=False,tv=None):
    im=house(ALL,act,EVERY+[cain]+(["suzan"] if suz else []),sill="broken",car=car,top=top); g0=im.copy(); im=otto(im,ot,84); im=mus(b.ppl("tv",im,tv if tv is not None else b.tv_pic(None)),m) if m else b.ppl("tv",im,b.tv_pic(None))
    for w in ((0,4),(1,3),(2,3)):
        if w not in act: s=win(im,*w,1); im[s]=im[s]*.50+SHADE*.16
    return smash(im)
def n19(): im=full(ALL); im=b.burst(bag(im),HX,1385,120,185,11); return cam(put(im,307,HX+10,HY+8,.50),540,960,1080)
def n20(): im=full({(0,1)},cain="cain:o",top="shut"); return cam(_pt(bag(im,180,None,-24),lambda c:([(c.move_to(x,y),c.line_to(x-14,y-8)) for x,y in ((140,520),(136,540),(142,560))],c.set_source_rgb(1,1,1),c.set_line_width(5),c.stroke())),0,600,CWD)
def n21(): im=full({(0,1),(2,1)},cain="cain:o",top="shut",suz=True); return cam(lines(bag(im,112,930,-16,.085),[(76,850,160),(112,832,200),(150,852,150)]),330,760,780)
def n22(): im=full({(0,4)},cain="cain:o",top="shut",suz=True); return cam(hood(im,118),0,1310,400,[("Perfetto.",440,560,500,190,104,(131,1338))])
def n23():
    im=full({(0,1),(1,3),(1,4)},cain="cain:o",top="shut",suz=True,m=0); im=hood(im,118); im=b.place(im,g(207),150,668,1296); im=_st(im,RUBY0(5),.37,463,1780,842,1925); cm=b.camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA); im=_st(im,cm,.50,0,1016,-4,2000)
    q=cv2.resize(im.clip(0,255),(1080,1920),interpolation=cv2.INTER_AREA); return _pt(q,b.bub(["Nothing ever","happens here."],470,850,470,170,(842,1322),((800,1017),(862,1017)),66),1).clip(0,255).astype(np.uint8)
S3=[(lambda:pamshot(1),"Pam: virve tarp zirkliu"),(lambda:pamshot(2),"kirpt"),(n3,"virve truksta"),(n4,"sekunde kabo ore"),(n5,"Cain tiesia ranka"),(n6,"aukstyn"),(n7,"zemyn, ta pati ranka"),(n8,"paleido"),(n9,"ar saugu?"),(n10,"palange skyla"),(n11,"ISDAUZIA LANGA"),(n12,"tyrejas pasigarsina TV"),(n13,"pozuoja kamerai"),(n14,"tai jis!"),(n15,"atsisuka per velai"),(n16,"Otto pastebi sveti"),(n17,"Open wide!"),(n18,"soka pats"),(n19,"BUM"),(n20,"Cain uztrenkia langa"),(n21,"krepsys krenta"),(n22,"Perfetto."),(n23,"Ruby nieko nemate")]
if __name__=="__main__":
    os.makedirs(ME4+"st3",exist_ok=True)
    for i,(f,n) in enumerate(S3,1):
        if not A_ or str(i) in A_: cv2.imwrite(ME4+"st3/%02d.png"%i,f())
    T=[]
    for i,(f,n) in enumerate(S3,1): a=cv2.resize(cv2.imread(ME4+"st3/%02d.png"%i),(450,800),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,46,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%d  %s"%(i,n),(10,32),0,.75,(25,25,25),2,cv2.LINE_AA); T.append(a)
    T+=[T[0]*0+255]*(-len(T)%6); cv2.imwrite(ME4+"Going_Down_kadrai_v3.png",np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
