"""Not Mine, round 2 of the strips (doc/virve_dad.md), on top of ../v10/nm10_film.py; frame(f) is the whole film.
   . /tmp/cv/env.sh; python3 nm11_film.py SHEET.png t,t,t | python3 nm11_film.py juostos   -> ../../juosteles/Not_Mine_dad_1.png, Not_Mine_shot_1.png, Not_Mine_2.json"""
import sys; A11=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/s5/v10","/home/claude/ag/heist/club"]
import nm10_film as R; from nm10_film import *; import club_kit as K_
_st,_pt,_cell=R._st,R._pt,R._cell
# ---------- dad_1: the front Dad of film 1 only; the office television on two rods
OFFICE="/home/claude/ag/e04/uptimez/season-2/episodes/inserts/follow-the-money/office/office_v1_cain_tv_clean.png"
TX,TY,TW=8,688,618; KT=TW/808.; SCR=(154,264,926,698)                         # the set's outer box in the office picture: 135..943 x 243..720; its screen
DX,RZ=808,K8.RAISE; SIGN=(740,407,1.12)                       # the sign stays on its brass rail, moved along it, clear of the rods
@b.once
def office_tv(near):
    """the office set and its rods, cut out of the canon picture; our picture on its screen. -> premultiplied BGRA, 1080 wide, the set's top left at (TX,TY)"""
    im=cv2.imread(OFFICE).astype(np.float32); z=im[236:726,128:950]; m=((z.max(2)<62)).astype(np.uint8); n,l,s_,_=cv2.connectedComponentsWithStats(m); m=(l==1+s_[1:,4].argmax()).astype(np.uint8)
    m[:5]=0; c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); a=cv2.drawContours(np.zeros(m.shape,np.uint8),[c],-1,1,-1)
    a=cv2.morphologyEx(cv2.copyMakeBorder(a,20,20,20,20,cv2.BORDER_CONSTANT),cv2.MORPH_OPEN,np.ones((25,25),np.uint8))[20:-20,20:-20]; a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.7)[...,None]
    x0,y0,x1,y1=SCR; w,h=x1-x0,y1-y0; z=z.copy(); z[y0-236:y1-236,x0-128:x1-128]=cv2.resize(screen(near),(w,h),interpolation=cv2.INTER_AREA); set_=np.dstack([z*a,a]); o=np.zeros((1920,1080,4),np.float32)
    A=np.float32([[KT,0,TX-7*KT],[0,KT,TY-7*KT]]); big=cv2.warpAffine(cv2.GaussianBlur(set_,(0,0),.35/KT),A,(1080,1920),flags=cv2.INTER_LINEAR)
    for x in (344,730):                                            # the canon rod, with an ink edge and a light line so that it is seen on the dark red wall
        r=im[60,x+2]; xx=int(round(TX+(x-135)*KT))-3; o[:TY+12,xx:xx+12,:3]=np.float32([26,18,24]); o[:TY+12,xx+2:xx+10,:3]=r*1.25; o[:TY+12,xx+3:xx+6,:3]=(158,150,146); o[:TY+12,xx:xx+12,3]=1
    return o*(1-big[...,3:])+big
NEAR=(96,176,905); WIDE_=((111-62-1,1221.,124.),(0,118,1080))                     # the near picture: the lion; the wide one: the bag and his face under it
@b.once
def screen(near):
    """the live picture on the screen: first the bag and his eyes under it, then the camera is close on the lion"""
    at_,(x,y,w)=((71,1221.,84.),NEAR) if near else WIDE_; q=live(at_=at_,key_="tv%d"%near).q; W,H=1544,868; h=int(w*H/W); p=cv2.resize(q[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    def f(c):
        c.rectangle(36,32,262,96); fill(c,(.88,.12,.14)); c.arc(84,80,17,0,7); c.set_source_rgb(1,1,1); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(70); c.move_to(122,105); c.show_text("LIVE")
        c.set_source_rgba(1,1,1,.055); c.move_to(0,0); c.line_to(520,0); c.line_to(250,H); c.line_to(0,H); c.close_path(); c.fill()
    return _pt(p,f,1)
def office(im,near): o=office_tv(near); return im*(1-o[...,3:])+o[...,:3]
LX,LY=[t_+(v-o)*KT for t_,v,o in ((TX,154+84/2,135),(TY,264+80/2,243))]          # the dot of LIVE
# --- the cards lie flat on the cloth, behind the stack and beside it
FLAT=((846,1446,.14),(815,1445,.04),(784,1447,-.07))
def flatcard(c,x,y,a,lift=0):
    def body(): c.save(); c.translate(x,y-lift); c.scale(1,.50); c.rotate(a); c.rectangle(-31,-42,62,84)
    c.save(); c.translate(3+lift*.3,6+lift*.8); body(); c.restore(); c.restore(); c.set_source_rgba(.02,.09,.06,.45); c.fill()
    body(); c.restore(); fill(c,(.97,.94,.90),3.4); c.save(); c.translate(x,y-lift); c.scale(1,.50); c.rotate(a); c.rectangle(-23,-34,46,68); c.set_source_rgb(.86,.42,.42); c.fill_preserve(); c.clip(); c.set_source_rgb(.97,.80,.77); c.set_line_width(2.2)
    for d in range(-80,81,11): c.move_to(d,-34); c.line_to(d+68,34); c.move_to(d,-34); c.line_to(d-68,34)
    c.stroke(); c.restore()
@b.once
def lid(n):
    """his blink as film 1 made it: the shut eyes of the same sheet (cell 16) on the same face"""
    p=_cell("dad16",n).copy(); m=np.zeros(p.shape[:2],np.float32); m[138:190,238:388]=1; m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; return p*(1-m)+_cell("dad16",16)*m
LOOK={"tv":(-9.,.5),"chip":(-5.,6.)}
def dad(n,eye):
    p=lid(n) if eye=="lid" else _cell("dad16",n); return shift_eyes(p,R.DEYE,*LOOK[eye]) if eye in LOOK else p
RAILX,LION=24,(318,470,106)                                                    # the right bracket goes 24 px to the right; his lion hangs between the two rods
@b.once
def wall():
    """his wall with the brass rail only on the sign's side: the paper behind the old rail is the same paper one pattern (253 px) lower"""
    D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); P=253; y0,y1,x0,x1=346,474,66,1012; src=im[y0+P:y1+P,x0:x1]
    lo=lambda y:cv2.blur(im[y-7:y+7,x0:x1].mean(0,keepdims=True),(61,1))[0]
    r0,r1=lo(y0-7)/lo(y0+P-7),lo(y1+7)/lo(y1+P+7); v=np.linspace(0,1,y1-y0)[:,None,None]; pa=src*(r0*(1-v)+r1*v); e=np.ones((y1-y0,x1-x0),np.float32); e[:6]*=np.linspace(0,1,6)[:,None]; e[-6:]*=np.linspace(1,0,6)[:,None]; e=e[...,None]; out=im.copy(); out[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-e)+pa*e
    def rail(a,b_,dx):                                                          # a piece of the painted rail, cut by its own ink line
        m=np.zeros(im.shape[:2],np.uint8)
        if a<200 or b_>960: bx=70 if a<200 else 970; cv2.rectangle(m,(bx+2,358),(bx+39,462),1,-1)
        m[398:421,a:b_]=1; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; A=np.float32([[1,0,dx],[0,1,0]]); q=cv2.warpAffine(im*m,A,(1080,1920)); m=cv2.warpAffine(m,A,(1080,1920))[...,None]; out[:]=out*(1-m)+q
    rail(300,770,210); rail(72,112,400); rail(800,1010,RAILX); return out
def room11(n,eye,cards,deg,stack,near):
    im=plaque(wall().copy(),*LION); im=K_.sign(im,*SIGN,deg); p=_cell("dad16",n); x0,y0,x1,y1=b.box(p)
    im=_st(im,dad(n,eye),1.50,OX(n),y1,DX,1496-RZ,z=1); im=K_.table(im,"front",.86); im=lower_stack(im) if stack else im; g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); im=K_.over(im,g_)
    if cards: im=_pt(im,lambda c:[flatcard(c,*q) for q in FLAT[:cards]],1)
    return office(im,near)
@b.once
def OX(n):
    """his nose line is the fixed point, not the box of the arms"""
    m=_cell("dad16",n)[40:200,:,3].max(0)>.5; x=np.where(m)[0]; return (x[0]+x[-1])/2
# time, drawing, eyes, cards on the cloth
ACT=((0,2,"",0),(.20,1,"",0),(.44,1,"tv",0),(.98,2,"tv",0),(1.06,3,"tv",0),(1.20,4,"tv",3),(1.80,4,"lid",3),(1.87,4,"",3),(3.90,4,"chip",3))
FLIP,LINE,JOG=1.92,2.46,1.20; CLOSER=.60
def club(t):
    u=t-T["club"]; n,eye,cards=at(ACT,u)[1:]; deg=180-30*int(cl((u-FLIP)/.36)*6.001) if u<FLIP+.40 else 30 if u<FLIP+.465 else 0; stack=u>=JOG; near=u>=CLOSER
    s=on(BG(("dad11",n,eye,cards,deg,stack,near),lambda:room11(n,eye,cards,deg,stack,near)),0,0,1080)
    if int(round((u+.14)*30))%30>=18: s.q=_pt(s.q,lambda c:(c.arc(LX,LY,8.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    if stack:                                                    # the cards push the top chip a little over the edge; after the line it slides off
        v=u-CH; x,y,a=(690-(5 if u<JOG+.066 else 9),1497,0) if v<0 else at(CHIP[1:],v+.066)[1:4]; h=max(0,1588-y)/90.
        if v>=.07: s.q=_pt(s.q,lambda c:(c.save(),c.translate(x+5,1603),c.scale(40*(1-.35*h),11*(1-.35*h)),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.03,.10,.07,.50*(1-.6*h)),c.fill()),1)
        s.q=_pt(s.q,lambda c:chip_(c,x,y,a,1+.35*(abs(a)>25)),1)
    if n==4 and eye=="":
        p=_cell("dad16",4); y1=b.box(p)[3]; mx,my=F.DM; lips(s,DX+(mx-OX(4))*1.5,1496-RZ+(my-y1)*1.5,52*1.5,lev("open",t+.14),skinof(p,290,246,320,252),0,(.60,.13))
    return bub(s,u,LINE,9,"We're open.",616,540,430,134,77,TIP,682)
TIP=(655,874)
# ---------- shot_1: the flash 4 frames; two frames after it the lamp flares up, hit, and only then it is dark
FL,HIT,DARK=4,2,6; TAIL11=(22,23,24,25,26,27); TS=R.TS=F.TS=M3.TS=Q.TS=161/30.   # two frames later than in v10: a 5 fps sheet, from frame 0 or as ffmpeg takes it, now catches the flash
def street(t):
    f=int(round((t-TS)*30)); 
    if t<T["vale"] or f<0: return R.street(t)
    x,y,k_=LAMP; lit=f<DARK; g=f-FL
    def mk(s):
        if lit: glow(s)
        carin(s)
        if not lit: s.q=dusk(s.q,NIGHT)
        return s
    s=still(("A2" if lit else "D")+"/st",mk,*Q.WIDE9); s.tint=None if lit else FIG
    if f<HIT: seated(s,118)
    elif f<16: seated(s,507,Q.HOP[min((f-HIT)//2,6)])
    else: seated(s,"k8",-2 if f<18 else 0)
    if not lit: s.tint=(.97,.95,.94)
    if f<FL: F.mus(s,"valo_pistoleta",24)
    else: F.mus(s,"issauna",TAIL11[g//2] if g//2<len(TAIL11) else 28,keep=20000)
    s.tint=None; lampin(s,x,y,k_,"ON" if f<HIT else "ON_HIT" if lit else "OFF",(y-HOLE)/k_)
    if HIT<=f<DARK: flare(s,f-HIT)
    if f<FL: s.st(flash(),(.15,.20,.20,.17)[f],14,F.flash_mid(),MUX+89,1450,8)
    else: v=cl((g/30.+.03)/.42); s.pt(lambda c:(c.save(),c.translate(312+26*v,1424+188*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))
    return s
def flare(s,i):
    """the lamp's last light: the whole glass goes white with short rays under it for two frames, then its usual yellow for two, then dark"""
    if i>1: return s
    def f(c):
        c.set_line_cap(1)
        for w,col in ((15,INK),(8,(1,.97,.74))):
            for q,l in ((-62,40),(-34,58),(0,66),(34,58),(62,40)): a=math.radians(90+q); X,Y=566+math.cos(a)*205,262+math.sin(a)*88; c.move_to(X,Y); c.line_to(X+math.cos(a)*l,Y+math.sin(a)*l); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        c.save(); c.translate(569,258); c.rotate(.02); c.scale(187,62); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(1,.99,.90); c.fill()
    s.q=_pt(s.q,f,1); return s
FN.update(ask=street,me=street,shot=street,club=club); frame=F.frame
def shown(f): NOW.update(q=f,f=10**6); return frame(f)
if __name__=="__main__" and A11 and A11[0].endswith(".png"):
    w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
    for x in A11[1].split(","): a=cv2.resize(shown(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
    L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A11[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
PL11={"dad_1":dict(old=[17.80,18.04,18.24,18.72,18.84,19.20,19.53,19.80,20.50,21.80],new=[17.80,18.04,18.24,18.50,18.77,19.20,19.53,19.80,20.50,21.80],a=(17.70,22.0),len=4.30,what="front Dad only. Cards; his eyes go to the office set; the camera there goes close on the lion and his hands stop; the cards go flat on the cloth and nudge the top chip; he blinks, looks at us; the sign flips; the line; the chip slides off, his eyes go down to it"),
      "shot_1":dict(old=[5.27,5.30,5.33,5.37,5.40,5.43,5.50,5.57,5.70,6.00],new=[5.33,5.37,5.40,5.43,5.47,5.50,5.57,5.63,5.77,6.00],a=(5.27,6.06),len=.79,what="flash 4 frames (was 2); from the third frame the post is hit and the lamp flares white for 2 frames; lit 2 more; dark from the seventh frame (was the third). The glass stays whole")}
def strips11():
    import json
    from PIL import Image,ImageDraw,ImageFont
    fo=lambda z,b_=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b_ else ""),z); c=cv2.VideoCapture(R.FILM)
    for n,d in PL11.items():
        w,h=300,533; S=Image.new("RGB",(90+len(d["new"])*(w+8),2*(h+38)+8),"white"); g=ImageDraw.Draw(S); P=[]
        for r,(k,L) in enumerate((("OLD",d["old"]),("NEW",d["new"]))):
            y=8+r*(h+38); g.text((8,y+h//2),k,font=fo(26),fill=(190,30,38) if r else (90,90,90))
            for i,t in enumerate(L):
                if r==0: c.set(cv2.CAP_PROP_POS_FRAMES,int(round(t*30))); q=c.read()[1]
                else: q=shown(int(round(t*FPS))); P.append(cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA))
                x=90+i*(w+8); S.paste(Image.fromarray(cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)[...,::-1]),(x,y)); g.text((x+4,y+h+3),"%.2f"%t,font=fo(22,False),fill=(30,26,28))
        S.save(R.OUTD+"Not_Mine_%s.png"%n); cv2.imwrite("/tmp/a2/270_%s.png"%n,np.hstack(P[1:8])); print(n,S.size,flush=True)
    json.dump([dict(n=n,old_start=d["a"][0],old_end=d["a"][1],new_len=d["len"],what=d["what"]) for n,d in PL11.items()],open(R.OUTD+"Not_Mine_2.json","w"),indent=1)
if __name__=="__main__" and A11==["juostos"]: strips11()
if __name__=="__main__" and A11 and A11[0].endswith(".mkv"):
    import resource,time,json
    a,z=(int(x) for x in A11[1].split("-")); oh=OWD*16//9; t0=time.time(); C_=CUTS(); O1=(int(T["drop"]*30),int((T["drop"]+.52)*30)); last=None
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",A11[0]],stdin=subprocess.PIPE)
    for f in range(a,z):
        c0=max(c for c in C_ if c<=f); q=f if O1[0]<=f<O1[1] else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
        if last is None or last[0]!=q or 0<=f-NOW["last"]<5: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait(); json.dump(NOW["log"],open(A11[0][:-3]+"json","w")); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
