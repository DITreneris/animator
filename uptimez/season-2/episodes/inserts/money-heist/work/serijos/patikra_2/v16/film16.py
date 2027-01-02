"""Going Up v16: a new end, one camera move and no cut after "Perfetto.": the doors shut, the lift goes down, the camera pulls back to the whole house and the street, Ruby in front with the gold mirror, her cameraman, LIVE. The rest is v15/film15.py.
   . /tmp/cv/env.sh; flock /tmp/render.lock python3 film16.py juosta"""
import sys; C16=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_2/v15")
from film15 import *; import film15 as M15
_stick,_paint=E11._stick,E11._paint; lips,draw_ruby,MO=(G9[k] for k in ("lips","draw_ruby","MO")); camman=sys.modules["lib4"].camman
# ---------- Ruby: her own whole drawing 16 (gold mirror, lipstick); 1: the other arm pose of the same drawing in this film; m: a talking mouth in her lips, the lipstick stays before it
LIPSTICK=[(486,566),(500,556),(520,562),(556,604),(584,640),(700,640),(700,900),(520,900),(520,690),(506,628)]
@S.once
def ruby16(k=0,m=""):
    p=lips(k).copy(); o=p.copy(); z=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32([(338,600),(352,612),(376,632),(402,645),(404,670),(345,672),(322,672),(312,664),(318,650),(332,622)])],1); p[z>0]=0      # the studio's wall between her hair and her neck
    if not m: return p
    M_=lambda q:(np.array(MO[q][0],float),MO[q][1]); a_,b_1=M_(m.split(">")[0]),M_(m.split(">")[-1]); mp,mk=(a_[0]+b_1[0])/2,(a_[1]+b_1[1])/2
    cx,cy=473,563; Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; r=np.hypot((X-cx)/84.,(Y-cy+3)/43.); a=np.clip((1.12-r)/.12,0,1)[...,None]; sk=np.median(p[520:530,380:410,:3].reshape(-1,3),0); p[...,:3]=p[...,:3]*(1-a)+sk*a
    p[...,:3]=_paint(p[...,:3].copy(),lambda c:(c.translate(cx,cy-6),c.scale(mk,mk),draw_ruby(c,mp)),1); t=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(t,[np.int32(LIPSTICK)],255); t=cv2.GaussianBlur(t.astype(np.float32)/255,(0,0),.8)[...,None]; return (p*(1-t)+o*t).astype(np.float32)
RK_,RPX,RPY,RX_,RY_=.37,463,1780,842,1925                      # her place and size, the cameraman's too: the end of Going Down (s4/gd_v4.py)
CK,CX_,CYB=.50,-4,2000
def gatve(q,w,V_,k,m):
    """what stands in the street, at the picture's own size; his screen shows what his camera sees: w is the street behind her"""
    x0,y0,W=V_; z=1080/W; p=ruby16(k,m); s=w[1250*Z:1513*Z,660*Z:1019*Z].copy(); s=_stick(s,p,RK_,RPX,RPY,RX_-660,RY_-1250); c=camman().copy(); h=c[272:474,347:623]; h[...,:3]=cv2.resize(s.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA)*h[...,3:]
    q=_stick(q,p,RK_,RPX,RPY,RX_-x0,RY_-y0,0,z=z); return _stick(q,c,CK,0,1016,CX_-x0,CYB-y0,0,z=z)
# ---------- the move. u 0: the last picture of "Perfetto."
LG,LL,CM0,CM1,RL16=.70,2.40,.10,1.42,1.45; N10=79; FIX=(769/(1-170/1080),152/(1-170/1080))
def lifty(u): q=cl((u-LG)/(LL-LG)); return mix(R[0],R[4],.45*q+.55*es(q))+(0 if u<LL else 5*math.exp(-(u-LL)*14)*math.cos((u-LL)*40))
def cam16(u): x=cl((u-CM0)/(CM1-CM0)); q=es(x)*(1-x)+(1-(1-x)**2.6)*x; W=170*(1080/170)**q; return FIX[0]*(1-W/1080),FIX[1]*(1-W/1080),W
MOU16=[(0,1),(1.15,0)]+[(RL16+d,m) for d,m in ((-.56+.30,"M"),(-.13,"M>P"),(-.10,"P"),(.0,"P>M"),(.03,"M>R"),(.07,"R"),(.15,"R>E"),(.19,"E"),(.23,"E>F"),(.26,"F"),(.35,"F>E"),(.38,"E"),(.48,"E>C"),(.52,"C"),(.61,"C>E2"),(.65,"E2"),(.72,"E2>grin"),(.76,"grin"))]          # her lips go picture by picture, with one between every two
def leaf16(q,V_,a,b,y):
    """the lift's steel door, drawn at the picture's own size, from x a to b"""
    z=1080/V_[2]; y0,y1=R[0]+OT,b_(0)-3
    def f(c):
        c.scale(1,1); c.translate(-V_[0],-V_[1]); c.rectangle(a,y0,b-a,y1-y0); c.set_source_rgb(.20,.25,.36); c.fill()
        if b-a>20: c.rectangle(a+7,y0+8,b-a-14,y1-y0-14); c.set_source_rgb(.15,.19,.29); c.fill(); c.rectangle(b-13,R[0]+92,4,26); c.set_source_rgb(.48,.56,.70); c.fill()
        for x in (a+1,b-1): c.move_to(x,y0); c.line_to(x,y1); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    return _paint(q,f,z)
DOOR=[(909,909),(872,909),(820,909)]+[(762,909)]*16+[(762,880),(762,845),(762,810)]          # picture by picture: it shuts across him and stays shut while the camera leaves; far away it comes to rest in the doorway, and the lit lift goes down small
SWAP=5
def p10(u):
    n=n_(u); t=tw(u); tc=n/FPS; y=lifty(tc); V_=cam16(tc); z=1080/V_[2]; UP[0]=False; im=rooms(17.66,y,0 if n<4 else None,("otto","vale"),robo(False,(.6,.05,.05)))
    if LG+.15<tc<LL-.1: im=lift_lines(im,y,False)
    if tc>=LL: im=_paint(im,lambda c:(c.arc(V10.LM,R[4]+WH/2,9,0,7),fill(c,(1,.83,.25),4)))
    q=view(im,*V_).astype(np.float32); o=q.copy(); w6=n<SWAP; p=fkr(6 if w6 else 8); h,w=p.shape[:2]; k=FKK*(.965 if w6 else .97); x=XC-(42 if w6 else 36)+(w-28)/2*k
    if not(n<len(DOOR) and DOOR[n]==(762,909)): q=_stick(q,p,k,w/2,h,x-V_[0],y+WH-2-V_[1]+14*k,0,z=z)          # behind the shut door nothing of him shows, not a shoe
    a,b,c_,d=IN_; X0,X1=int((a-V_[0])*z),int((c_-V_[0])*z); Y0,Y1=max(0,int((y-6+b-V_[1])*z)),max(0,int((y-6+d-V_[1])*z)); o[Y0:Y1,X0:X1]=q[Y0:Y1,X0:X1]; q=o
    if 0<n<len(DOOR)-1: q=leaf16(q,V_,*DOOR[n],y)
    m=[v for s_,v in MOU16 if tc>=s_-1e-3][-1]; q=gatve(q,im,V_,*((m,"") if isinstance(m,int) else (0,m)))
    return bubp(q,"Perfect.",236,1092,318,108,72,(712,1352),n_(tc-RL16+.03)) if tc>=RL16-.03 else q
M12.SPL=SPL=[q for q in SPL if q[0]<20.4]+[(20.5,23.6,N10,p10,"")]; TAB=M12.TAB=M14.TAB=M15.TAB=M12.table(); N16=M12.N12=len(TAB); PE=[k for k,(q,_k) in enumerate(TAB) if q is p10][0]/FPS
def start16(fn): return [k for k,(q,_k) in enumerate(TAB) if q is fn][0]/FPS
if __name__=="__main__" and C16:
    O_=S_+"patikra_2/v16/"
    if C16[0]=="laikai":
        C_=json.load(open(S_+"patikra_2/v15/cuts.json")); C_=[q for q in C_ if q[0]!="veidrodis"]; C_[-1][2]=round(N16/FPS,4); json.dump(C_,open(O_+"cuts.json","w"))
        json.dump(dict(N=N16,PE=PE,RL=RL16,LG=LG,LL=LL,start=dict(zip("1234567",(start16(f_) for f_ in (p1,p6,p3b,p4,p5,p7,p8)))),segs=[[math.ceil(a*FPS-.02)/FPS,math.ceil(b*FPS-.02)/FPS,n/FPS] for a,b,n,_f,_w in SPL]),open(O_+"laikai.json","w")); print(N16,PE,C_)
    elif C16[0]=="juosta":
        M12.ENT["Perfect."]=0; I=[(-.03,"Perfetto., as now"),(.10,"the door shuts across him"),(.37,"at once the camera leaves"),(.67,"back and down"),(1.0,"Ruby on the right"),(1.40,"wide"),(1.80,"Perfect.")]; L=[]
        def kl(f,t): q=cv2.copyMakeBorder(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA),0,40,0,8,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(q,t,(4,988),0,.62,(30,20,20),1,cv2.LINE_AA); return q
        for n,(u,t) in enumerate(I): f=frame(int((PE+u)*30+.5)); cv2.imwrite("/tmp/a5/e_%d.png"%n,f); L.append(kl(f,"%.2f s  %s"%(PE+u,t)))
        f=frame(N16-1); cv2.imwrite("/tmp/a5/e_9.png",f); v=cv2.VideoCapture(S_+"siusti/Going_Down_juodrastis.mp4"); gd=None
        while True:
            ok,a=v.read()
            if not ok: break
            gd=a
        r2=np.hstack([kl(f,"%.2f s  Going Up, last picture"%((N16-1)/30)),kl(gd,"Going Down, last picture")]); m=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); r1=np.hstack(L); w=np.full((1000,r1.shape[1],3),255,np.uint8); w[:,:r2.shape[1]]=r2; w[:480,r2.shape[1]+20:r2.shape[1]+290]=m; cv2.putText(w,"270 px",(r2.shape[1]+24,508),0,.62,(30,20,20),1,cv2.LINE_AA)
        cv2.imwrite(S_+"juosteles/Going_Up_pabaiga.png",np.vstack([r1,w]))
    else:
        a,b=(int(x) for x in C16[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","libx264","-qp","0","-preset","ultrafast",C16[0]],stdin=subprocess.PIPE)
        for f in range(a,min(b,N16)): p.stdin.write(cv2.resize(frame(f),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
