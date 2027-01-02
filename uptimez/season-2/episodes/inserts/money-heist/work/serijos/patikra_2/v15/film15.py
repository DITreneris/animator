"""Going Up v15: one polish round on v14 (no Vale). Theft opens on his grip, one bag drawing with one dark outline in the whole film, the robot's eye .5 s, one pose in the mirror, shorter door / dentist / creep.
   . /tmp/cv/env.sh; flock /tmp/render.lock python3 film15.py OUT.mkv a-b | laikai | juosta"""
import sys; C15=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2/v14")
from film14 import *; import film14 as M14,inspect
E11,V10=M12.E,M12.E.V; _paint,_stick=E11._paint,E11._stick; G9=V10.g; NS=(G9,V10.__dict__,E11.__dict__,M12.__dict__,M14.__dict__,globals())
DARK_=np.float32((26,18,24))                                  # BGR, the ink of film 5's bag
def allns(n,f): [d.__setitem__(n,f) for d in NS]
def dark(p,a,r): d=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))),(0,0),.8)*(1-p[...,3]); return (p+np.dstack([DARK_*d[...,None],d])).astype(np.float32)
# ---------- one bag: the one of his sheets (nauji/filipe_k4), cut out whole; only the corner under his hand is drawn
@S.once
def bag15():
    K=3.83; a=nkey(NA+"filipe_k4.png"); M=np.float32([[-K,0,600+210*K],[0,K,812-401*K]]); X=lambda x,y:(600+(210-x)*K,812+(y-401)*K)
    OUTL=[(93,372),(95,350),(103,322),(112,299),(121,289),(134,285),(172,281.5),(186,279),(200,279),(283,273.5),(296,276),(306,289),(316,311),(322,335),(325.5,355),(324,371),(313,378),(290,383),(215,395.5),(160,402),(140,401.5),(104,387),(96,381)]
    HAND=[(168,284),(169,262),(175,250),(189,236),(203,229.5),(224,230),(240,236),(254,250),(266,271),(274,290),(276,302),(262,290),(247,272),(247,278),(236,278),(236,256),(229,245),(217,241.5),(205,244),(196,256),(192,279),(192,300),(181,300),(181,262),(184,250),(178,262),(175,284)]
    m=np.zeros((900,1200),np.float32)
    for P in (OUTL,HAND): q=np.zeros((900,1200),np.uint8); cv2.fillPoly(q,[np.int32([(x*16,y*16) for x,y in (X(*p) for p in P)])],255,cv2.LINE_AA,4); m=np.maximum(m,q/255.)
    Y_,X_=np.mgrid[:a.shape[0],:a.shape[1]]; q=a[...,:3]/np.maximum(a[...,3:],.05); hole=(Y_<281)&(X_>176)&(X_<282)&(((q[...,0]>q[...,2]+60)&(q[...,0]>150))|(q.min(2)>120)|(a[...,3]<.4)); hole=cv2.warpAffine(cv2.GaussianBlur(cv2.dilate(hole.astype(np.float32),np.ones((3,3),np.uint8)),(0,0),.5),M,(1200,900)); m=cv2.GaussianBlur(m,(0,0),5.); m=np.clip((m-.5)*5+.5,0,1)*(1-np.clip(hole*1.5,0,1)).astype(np.float32)
    b_=cv2.warpAffine(a,M,(1200,900),flags=cv2.INTER_CUBIC).clip(0,255); b_=b_[...,:3]/np.maximum(b_[...,3:],.05)
    def f(c):
        def pl(P,col): c.new_path(); [c.line_to(*X(*p)) for p in P]; c.close_path(); c.set_source_rgb(*col); c.fill()
        def ln(P,w,col=(.09,.07,.10)): c.new_path(); c.move_to(*X(*P[0])); c.curve_to(*X(*P[1]),*X(*P[2]),*X(*P[3])); c.set_source_rgb(*col); c.set_line_width(w*K); c.stroke()
        pl([(104,318),(112,299),(121,289),(134,285),(181,280),(181,311),(151,311),(147,300),(136,298),(128,306),(122,318)],(.19,.40,.27)); pl([(104,320),(112,299),(121,288.5),(130,290),(138,297),(145,313),(132,313),(120,320)],(.12,.28,.20)); pl([(122,288),(134,284.5),(181,280),(181,286),(140,290)],(.22,.37,.27))
        c.set_line_cap(1); ln([(122,288.5),(134,287),(142,300),(146,314)],1.5); ln([(128,291),(142,289.4),(162,287),(181,285.8)],1.3); c.set_dash([4*K,2*K]); c.set_line_cap(0); ln([(140,297),(152,295.6),(166,294.2),(181,293)],2.2,(.86,.77,.30)); ln([(133,299),(130,302),(127,306),(126,312)],2.2,(.80,.70,.42)); c.set_dash([])
        ln([(171,262),(169,270),(169,276),(169,283)],6.5,(.20,.17,.18))
    b_=_paint(b_.copy().astype(np.float32),f,1); hx,hy=[int(v) for v in X(0,0)]; p=np.dstack([b_*m[...,None],m]).astype(np.float32)
    s=D2.sticker(1.); z=224/248.; x,y=X(239,340); s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); h,w=s.shape[:2]; x0,y0=int(x-w/2),int(y-h/2); q=p[y0:y0+h,x0:x0+w]; p[y0:y0+h,x0:x0+w]=q*(1-s[...,3:])+s
    k=cv2.GaussianBlur(cv2.dilate((m>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21))),(0,0),2.)[...,None]; o=np.dstack([DARK_*k,k]); return (o*(1-p[...,3:])+p).astype(np.float32)
allns("LIT",bag15)
@S.once
def fkr15(n):
    p=np.pad(fk(n),((14,14),(14,14),(0,0))); a=p[...,3]; c=p[...,:3]/np.maximum(a[...,None],.05); q=((c[...,1]>c[...,2]+12)&(c[...,1]>c[...,0]+4)&(a>.6)).astype(np.uint8); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k_,l,s_,_c=cv2.connectedComponentsWithStats(q)
    return p if k_<2 or s_[1:,4].max()<2500 else dark(p,(l==1+int(s_[1:,4].argmax())).astype(np.float32),3)
allns("fkr",fkr15)
# ---------- the theft: the close shot opens on his grip; he pulls, the handles go tight, the bottom stays; then it comes off
CAM=(599,189,118)                                            # the robot's whole face and antenna left, his hug right
@S.once
def k8f():
    """nauji/filipe_k8: he hugs the bag and looks at the robot; the line that the key had eaten is closed behind it"""
    p=np.pad(nkey(NA+"filipe_k8.png"),((4,4),(4,4),(0,0))); p[440:]=0; k=cv2.GaussianBlur(cv2.dilate((p[...,3]>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(0,0),.7)[...,None]; return (np.dstack([np.float32((15,13,23))*k,k])*(1-p[...,3:])+p).astype(np.float32)
def closev(V_,draw,e=(.6,.05,.05)):
    """film12's close(), with the camera free"""
    M12.CU=tuple(V_); GB=M12.GB_; K_="cu%.1f"%V_[0]; GB.pop("cu",None)
    if K_ in GB: GB["cu"]=GB[K_]
    q=M12.close(draw,e); GB[K_]=GB["cu"]; return q
def hug(q,st,pt,dy=0): q=pt(st(q,k8f(),HK,HX,HY,BGX+HDX,BGY+1+dy),desk); return pt(q,lambda c:(c.rectangle(604,390.1,90,2.9),c.set_source_rgb(24/255,13/255,16/255),c.fill()))          # the desk's bottom line goes over its panel
HK,HX,HY,HDX=.212,137,388,-1
def p3b(u):
    k=n_(u)//2
    def d(q,st,pt):
        s=(.985,.995,1.010,1.022,1.014,1.028,.995,1.,1.)[k]; dy=(0,0,0,0,0,0,1.5,1.5,1.5)[k]
        p=k3f(); h=p.shape[0]; p=cv2.warpAffine(p,np.float32([[1,0,0],[0,s,20+411*(1-s)]]),(p.shape[1],h+20),flags=cv2.INTER_LINEAR); q=pt(st(q,p,.212,137,431,BGX,BGY+1-dy),desk)
        return pt(q,lambda c:(c.save(),c.translate(BGX,BGY+2.5),c.scale(24,1.7),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.25,.12,.05,.55),c.fill())) if dy else q
    w=(0,)*8+(.3,.8); w=w[k]; V_=[mix(a,b,w) for a,b in zip((634,221,94),CAM)]
    return closev(V_,d if k<9 else lambda q,st,pt:hug(q,st,pt,1.5))
# ---------- the robot's one eye, close: half a second; then wide, he is already at the lift
DUCK={10:1,12:3,14:6,16:8,18:9,20:9.5,22:9.5,24:9.5,26:9,28:7,30:4}          # it looks: he sinks behind the desk with the bag, whole; it sleeps: he comes up
def p7(u):
    n=n_(u)//2*2; SH,HF,OP=(.6,.05,.05),(.9,.05,.45),(1,.05,1)
    if n<32: return closev(CAM,lambda q,st,pt:hug(q,st,pt,DUCK.get(n,0)),SH if n<6 or n>=26 else HF if n in (6,24) else OP)
    k=(n-32)//2; fl=FL(0); return view(through(topr(0,bag_=False,e=SH),0,lambda q:putk(q,(18,18,5,5,5,5)[k],(XC-66,XC-55,XC-44)[min(k,2)],fl-(0,3,0)[min(k,2)])),*V0)
def p9(u): return front((.08+.92*u/.8667)*DIN)
def p8(u): t=tw(u); UP[0]=True; return view(ottow(*((224,76,0,1.) if t<.06 else (227,80,0,.95) if t<.13 else (227,80,0,1.)),5.8),*VO)
# ---------- creep and hammering, tighter
M14.KR=.54; M14.HIT=HIT=(.333,.467,.60); _s=inspect.getsource(M14.p6).replace("u<.37","u<.28").replace("u<.40","u<.27"); exec(_s,M14.__dict__); p6=M14.p6; HIT=M14.HIT
# ---------- the mirror: one pose, hugging the bag
_s=inspect.getsource(E11.s8); i=_s.index("        if t<20.90"); j=_s.index("        return putk(q,8,"); _s=_s[:i]+_s[j:].replace("XC-36,fl-(3 if t<RL+.09 else 0)","XC-36,fl",1); exec(_s,E11.__dict__); E11.SHOTS[-1]=(20.48,E11.s8)
_s=inspect.getsource(E11.s7); a_="        if t<17.56: return"; assert a_ in _s and "if t<G0: return putk(q,2" in _s; exec(_s.replace(a_,"        if t<G0: return",1),E11.__dict__); E11.SHOTS[-2]=(16.30,E11.s7)          # he holds the reach until his hands are on the handles
def none(u): raise SystemError
L_=M12.SPL; M12.SPL=SPL=[(2.60,3.6667,26,p9,""),L_[0],(5.7667,6.3333,10,p8,""),(A0,B0,24,p6,""),[q for q in L_ if q[3] is p5][0],(17.72,18.40,20,p3b,""),(18.40,19.5333,44,p7,""),[q for q in L_ if q[3] is p4][0],(20.7333,20.9333,0,none,"")]; SPL.sort(key=lambda q:q[0])
TAB=M12.TAB=M14.TAB=M12.table(); N15=M12.N12=len(TAB); frame,new=M12.frame,M12.new
def start(fn): return [k for k,(q,_k) in enumerate(TAB) if q is fn][0]/FPS
if __name__=="__main__" and C15:
    O_=S_+"patikra_2/v15/"
    if C15[0]=="laikai":
        C_=[("virsus",0),("durys",start(p9)),("vestibiulis",new(3.6667)),("Otto",new(4.1667)),("mygtukas",new(4.9333)),("Otto 2",start(p8)),("liftas",new(6.3333)),("rankos",start(p3b)),("vagyste",start(p7)+32/FPS),("Perfetto",start(p4)),("veidrodis",new(20.5)),("",N15/FPS)]
        json.dump([[a,round(b,4),round(d,4)] for (a,b),(_c,d) in zip(C_,C_[1:])],open(O_+"cuts.json","w")); json.dump(dict(N=N15,start=dict(zip("1234567",(start(f_) for f_ in (p1,p6,p3b,p4,p5,p7,p8)))),segs=[[math.ceil(a*FPS-.02)/FPS,math.ceil(b*FPS-.02)/FPS,n/FPS] for a,b,n,_f,_w in SPL]),open(O_+"laikai.json","w")); print(N15,C_,start(p7))
    elif C15[0]=="juosta":
        a3,a7=int(start(p3b)*30+.5),int(start(p7)*30+.5); I=[(a3-2,"he holds the reach"),(a3,"grip"),(a3+13,"it tears off"),(a3+16,"camera goes left"),(a7+2,"both eyes shut"),(a7+20,"one eye, .5 s, he sinks"),(a7+28,"shut"),(a7+40,"wide, at the lift")]; L=[]
        for i,t in I: f=frame(i); cv2.imwrite("/tmp/a5/j_%d.png"%len(L),f); q=cv2.copyMakeBorder(cv2.resize(f,(405,720),interpolation=cv2.INTER_AREA),0,34,0,6,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(q,"%.2f %s"%(i/30,t),(4,742),0,.52,(30,20,20),1,cv2.LINE_AA); L.append(q)
        cv2.imwrite(S_+"juosteles/Audito_Going_Up.png",np.hstack(L))
    else:
        a,b=(int(x) for x in C15[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","libx264","-qp","0","-preset","ultrafast",C15[0]],stdin=subprocess.PIPE)
        for f in range(a,min(b,N15)): p.stdin.write(cv2.resize(frame(f),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
