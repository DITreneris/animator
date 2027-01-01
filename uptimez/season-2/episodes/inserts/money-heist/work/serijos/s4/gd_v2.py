"""Going Down (4 serija), kadrai v2: kamera leidžiasi kartu su Filipe, šviečia tik veikiantis langas.  . /tmp/cv/env.sh; python3 kadrai_v2.py [nr ...]"""
import sys,os; ARGS=sys.argv[1:]; sys.argv=["x"]; ME4="/home/claude/ag/heist/serijos/s4/"; [sys.path.insert(0,p) for p in ("/home/claude/ag/heist/namas/H","/home/claude/ag/heist/serijos/s2")]
import going_up as GU; RUBY0=GU.ruby
import film as M, importlib.util as U, cv2, numpy as np
sp=U.spec_from_file_location("b4",ME4+"build.py"); b=U.module_from_spec(sp); sp.loader.exec_module(b); b.ruby=RUBY0
Z,CX,RY,WW,WH,INK=b.Z,b.CX,b.RY,b.WW,b.WH,b.INK; b_,win,SL=b.b_,b.win,b.SL; _st,_pt=M._stick,M._paint; fill=b.fill; C=1080
SHADE=np.float32((58,34,24)); X0,Y0=118+(958-b.DENT[0])*.40,1500; HX,HY=118,Y0+(b.DENT[1]-1010)*.40      # the hood under his seat
@b.once
def g(n): return b.rgba(ME4+"lapas/fk_%d.png"%n)
@b.once
def hug():
    """he hugs the bag; its sticker drawn again, so it says YES."""
    p=g(118).copy(); h,w=p.shape[:2]
    def f(c):
        c.translate(105,142); c.rotate(-.50); c.scale(.86,1); c.arc(0,0,17,0,7); c.set_source_rgb(.12,.25,.62); c.fill(); c.arc(0,0,17,-1.2,1.6); c.set_source_rgb(.80,.15,.17); c.set_line_width(3); c.stroke(); c.arc(0,0,14,0,7); c.set_source_rgb(.98,.97,.93); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(13); e=c.text_extents("YES."); c.move_to(-e.width/2-e.x_bearing,4.5); c.set_source_rgb(*INK); c.show_text("YES.")
    im=_pt(p[...,:3].copy(),f,1); p[...,:3]=np.where(p[...,3:]>.95,im,p[...,:3]); return p
def put(im,n,x,y,k=.44,ax=.5,ay=1.,rot=0): p=hug() if n==118 else g(n); h,w=p.shape[:2]; return _st(im,p,k,w*ax,h*ay,x,y,rot)
def house(lit,act,people=(),tv=None,top="open",sill="ok",car="ok"):
    """lit: uždegti langai; act: tie, kuriuose dabar kas nors vyksta; kiti prigesinti"""
    im=b.PL.copy()
    if top=="shut": im=b.shut(im)
    if sill=="broken": im=b.broken(im)
    for p in people:
        if p=="robot": im=M.robw(im,(False,0,(0,1,1),0))
        elif p[:2]=="c:": q=im.copy(); n,x=p[2:].split(","); q=put(q,int(n),float(x),b_(1)-4,.50,0); im[win(im,0,1)]=q[win(im,0,1)]
        else: im=b.ppl(p,im.copy(),tv)
    for i in range(3):
        for j in range(5):
            if i==2 and j==4: continue
            s=win(im,i,j,1)
            if (i,j) not in lit: a=im[s].mean(2,keepdims=True); im[s]=SHADE*.80+(a*.6+im[s]*.4)*.10
            elif (i,j) not in act: im[s]=im[s]*.50+SHADE*.16
    im=M.cabin2(im,RY[0]); im=_pt(im,lambda c:[(c.arc(b.LM,RY[j]+WH/2,9,0,7),fill(c,(1,.83,.25) if j==0 else (.20,.24,.36),4)) for j in range(5)])
    im=_pt(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    im=_st(im,b.don_car("back"),.40,958,1010,X0,Y0); return _st(im,b.don_car("front") if car=="ok" else b.dent_car(),.40,958,1010,X0,Y0)
def lean(im,n,px,x,y=None):
    """Cain pro šoninį langą: piešinio taškas px ties siena; kojos lieka kambaryje"""
    o=im.copy(); p=g(n); im=_st(im.copy(),p,.50,px,p.shape[0],x,(y or b_(1)-4)); s=(slice((SL(1)+1)*Z,(b_(1)+40)*Z),slice(0,228*Z)); im[s]=o[s]; s=(slice((b_(1)-1)*Z,(b_(1)+40)*Z),slice(228*Z,420*Z)); im[s]=o[s]; return im
def bag(im,x=186,y=None,rot=0,k=.070): return _st(im,b.bagl(),k,630,840 if y is None else 600,x,y or SL(1)+2,rot)
def lines(im,L): return _pt(im,lambda c:([(c.move_to(x,y),c.line_to(x,y-d)) for x,y,d in L],c.set_source_rgb(.93,.94,.97),c.set_line_width(5),c.stroke()))
def stub(im): return b.stub(im)
def cam(im,cx,cy,W,say=(),post=None):
    H=W*16/9; x0=min(max(0,cx-W/2),1080-W); y0=min(max(0,cy-H/2),1920-H); s=C/W/Z; q=cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); k=C/W
    if post: q=post(q)
    for tx,x,y,w,h,size,(tx_,ty_) in say: q=M.bub(q,tx,x,y,w,h,size,((tx_-x0)*k,(ty_-y0)*k))
    return q.clip(0,255).astype(np.uint8)
P0={(0,0),(1,2)}; P1=P0|{(0,1)}; P2=P1|{(0,2)}; P3=P2|{(0,3),(1,3),(2,3)}; P4=P3|{(0,4)}; ALL={(i,j) for i in range(3) for j in range(5)}-{(2,4)}
NW=620; CWD=460; PPL=["c:109,200","vale"]
def k1(): im=house(P0,{(0,0)},["pam:12","vale"]); im=put(bag(stub(im),150,490,-14),111,104,612); return cam(im,540,960,1080)
def k2(): im=house(P0,{(0,0)},["pam:12","vale"]); im=put(bag(stub(im)),112,104,620); return cam(im,0,560,CWD)
def k3(): im=house(P1,{(0,1)},["pam:15","vale"]); im=lean(bag(stub(im)),102,0,164); return cam(put(im,101,96,592,.50),0,600,CWD)
def k4(): im=house(P1,{(0,1)},["pam:15","vale"]); return cam(lean(bag(stub(im)),104,150,178),0,600,CWD,[("Vote Cain!",590,300,470,175,92,(252,457))])
def k5(): im=house(P1,{(0,1)},["pam:15","vale"]); return cam(lean(bag(stub(im)),105,138,178),0,600,CWD,[("Vote Cain!",590,300,470,175,92,(252,457))])
def k6(): im=house(P1,{(0,1)},["pam:15","vale"]); im=lean(bag(stub(im)),107,0,160); return cam(put(im,106,92,610,.50),0,620,CWD)
def k7(): im=house(P2,{(1,2),(0,2)},["c:109,200","vale"]); return cam(put(bag(im),113,178,SL(2)+52,.44),0,790,NW)
def k8(): im=house(P2,{(1,2)},["c:109,200","vale"],sill="broken"); return cam(lines(put(bag(im),115,108,930,.44),[(60,750,70),(104,730,90),(150,752,60)]),0,830,NW,[("Obviously.",430,380,560,190,100,(470,722))])
def k9(): im=house(P3,{(0,3),(1,3),(2,3)},PPL+["pam:15","must:3","tv"],tv=b.tv_pic(g(114)),sill="broken"); return cam(put(bag(im),114,170,SL(3)+1,.43),380,985,760)
def k10(): im=house(P3,{(0,3),(1,3),(2,3)},PPL+["pam:15","must:4","tv"],tv=b.tv_pic(None),sill="broken"); return cam(lines(put(bag(im),115,110,1150,.44),[(60,975,70),(104,955,90),(150,977,60)]),380,985,760)
def k11(): im=house(P4,{(0,4)},PPL+["pam:15","must:4","tv","otto"],tv=b.tv_pic(None),sill="broken"); return cam(put(bag(im),114,170,SL(4)+1,.43) if 0 else put(bag(im),117,176,SL(4)+52,.44),0,1225,500,[("Open wide!",400,420,560,190,100,(318,1150))])
def k12(): im=house(P4,{(0,4)},PPL+["pam:15","must:4","tv","otto"],tv=b.tv_pic(None),sill="broken"); return cam(put(bag(im),116,102,1300,.44),0,1225,500)
def hood(im,n,k=.50): return put(im,n,HX+6,HY+66,k)
def k13(): im=house(ALL,ALL,["don","vale","must:4","tv","otto","pat","robot","boy","c:109,200"],tv=b.tv_pic(None),sill="broken",car="dent"); im=b.ppl("pam:15",im); return cam(hood(b.burst(bag(stub(im)),HX,1390,125,175),117),540,960,1080)
def k14(): im=house(ALL,{(0,0),(1,0)},["pam:14","don","boy","c:109,200","vale","must:4"],sill="broken",car="dent"); return cam(stub(bag(im)),330,420,600)
def k15(): im=house(ALL,{(0,1),(2,1)},["cain:o","boy","suzan","pam:14","don","vale","robot","must:4","tv","otto","pat"],tv=b.tv_pic(None),top="shut",sill="broken",car="dent"); return cam(lines(bag(im,120,690,-16,.085),[(76,620,120),(120,600,150),(164,622,110)]),0,600,760)
def k16(): im=house(ALL,{(0,4),(1,4)},["otto","pat","must:4","tv"],tv=b.tv_pic(None),top="shut",sill="broken",car="dent"); return cam(hood(im,118),0,1310,400,[("Perfetto.",440,560,500,190,104,(131,1338))])
def crew(q,door=True):
    im=cv2.resize(q.astype(np.float32),None,fx=2,fy=2) if 0 else q.astype(np.float32); return im
def k17():
    im=house(ALL,{(1,3),(1,4)},["pam:14","don","robot","cain:o","boy","suzan","vale","otto","pat","tv"],tv=b.tv_pic(None),top="shut",sill="broken",car="dent"); im=hood(im,118)
    im=b.place(im,b.rgba(b.H_+"poz/tyrejas_13.png"),150,672,1296); im=_st(im,RUBY0(5),.37,463,1780,842,1925); cm=b.camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA); im=_st(im,cm,.50,0,1016,-4,2000)
    return cam(im,540,960,1080,[("Nothing ever\nhappens here.",90,1290,430,170,62,(800,1480))] if 0 else ()) if 0 else im
SH=[(k1,"virve nukirpta"),(k2,"pasiziuri i mus"),(k3,"Cain tiesia ranka"),(k4,"pagavo! aukstyn"),(k5,"zemyn"),(k6,"paleido"),(k7,"Vale: palauk"),(k8,"palange nuluzta"),(k9,"mato save TV"),(k10,"tyrejas ziuri: tuscia"),(k11,"Otto"),(k12,"soka pats"),(k13,"BUM: uzsidega namas"),(k14,"kur kava?"),(k15,"langas numeta krepsi"),(k16,"krepsys krito jam")]
def k17b():
    im=k17().clip(0,255); q=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); f=b.bub(["Nothing ever","happens here."],470,850,470,170,(842,1322),((800,1017),(862,1017)),66); return _pt(q,f,1).clip(0,255).astype(np.uint8)
SH.append((k17b,"Ruby nieko nemate"))
if __name__=="__main__":
    os.makedirs(ME4+"st2",exist_ok=True)
    for i,(f,n) in enumerate(SH,1):
        if not ARGS or str(i) in ARGS: cv2.imwrite(ME4+"st2/%02d.png"%i,f())
    T=[]
    for i,(f,n) in enumerate(SH,1): a=cv2.resize(cv2.imread(ME4+"st2/%02d.png"%i),(450,800),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,46,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(a,"%d  %s"%(i,n),(10,32),0,.75,(25,25,25),2,cv2.LINE_AA); T.append(a)
    T+=[T[0]*0+255]*(-len(T)%6); cv2.imwrite(ME4+"Going_Down_kadrai_v2.png",np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
