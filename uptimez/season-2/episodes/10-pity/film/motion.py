"""E10 step 4: silent motion test. film order: 1a 1b 1c | 5c 6b | 8a 8b, then 1a again to show the seam"""
from stills import *
import subprocess,sys
e=lambda a,b,t:float(np.clip((t-a)/(b-a),0,1)); so=lambda u:1-(1-u)**3; sm=lambda u:u*u*(3-2*u)
def warp(im,sp,M):
    p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,np.float32(M),(W,H),flags=cv2.INTER_AREA); a=np.clip(f[...,3:],0,255)/255; im[:]=im*(1-a)+np.clip(f[...,:3],0,255); return a[...,0]
def over(d,s): a=s[...,3:]/255; d[...,:3]=d[...,:3]*(1-a)+s[...,:3]*a; d[...,3]=np.maximum(d[...,3],s[...,3]); return d
# ---- the car in its parts
G=greenkey(cv2.imread('g1_1920.png')); Hh,Ww=G.shape[:2]; fm=np.zeros((Hh,Ww),np.uint8)
FP=[(0,0),(1143,0),(1143,440),(1136,466),(1130,472),(1140,476),(1150,483),(1152,489),(1195,506),(1202,501),(1212,500),(1220,494),(1230,498),(1236,492),(1244,480),(1248,464),(1254,450),(1264,446),(1275,451),(1277,468),(1275,474),(1290,470),(1318,461),(1328,466),(1330,474),(1342,480),(1345,490),(1340,500),(1342,510),(1338,522),(1330,530),(1330,540),(1318,544),(1300,550),(1285,554),(1305,562),(1314,576),(1316,610),(1316,636),(1360,637),(1440,639),(1520,644),(Ww,644),(Ww,Hh),(0,Hh)]
cv2.fillPoly(fm,[np.int32(FP)],1); F_=G.copy(); F_[...,3]*=fm
yy,xx=np.mgrid[:Hh,:Ww]; line=np.interp(xx[0],[0,800,1080,1150,1200,1316],[664,660,654,650,645,636])[None]; blue=(F_[...,0]>F_[...,2]+18)
SEAT=np.int32([(1120,656),(1120,486),(1152,487),(1195,506),(1262,540),(1296,557),(1312,576),(1316,640)])
dm=((xx>792)&(yy<line)&((xx<1346))&~(blue&(xx>1140)&(yy>484))).astype(np.uint8); DONC=F_.copy(); DONC[...,3]*=dm
BODY=F_.copy(); BODY[...,3]*=1-dm; z=np.zeros((Hh,Ww,4),np.uint8); cv2.fillPoly(z,[SEAT],(80,44,20,255),cv2.LINE_AA); cv2.polylines(z,[SEAT],True,(28,14,10,255),8,cv2.LINE_AA); z[(yy>line)]=0; BODY=over(z.astype(np.float32),BODY)
WC=[(470,881),(1371,881)]; WR=131; WH_=[]
for (cx,cy) in WC:
    q=G[cy-WR-4:cy+WR+4,cx-WR-4:cx+WR+4].copy(); y_,x_=np.mgrid[-WR-4:WR+4,-WR-4:WR+4]; q[...,3]=np.clip(WR-np.hypot(x_,y_)+.5,0,1)*255; red=(np.hypot(x_,y_)>108)&(q[...,2]-q[...,0]>12); q[red,:3]=(34,20,24); WH_.append(q); cv2.circle(BODY,(cx,cy),WR-6,(22,14,16,255),-1,cv2.LINE_AA)
BODY[948:]=0
CS=.82; CAR_CARD=board(CARD0,24)
def carimg(pitch=0,lean=0,roll=0,dy=0,card=True):
    """pitch: nose down, degrees; lean: Don alone; roll: wheels"""
    o=np.zeros((Hh,Ww,4),np.float32); L=np.zeros((Hh,Ww,4),np.float32)
    def lay(sp,M):
        p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,np.float32(M),(Ww,Hh),flags=cv2.INTER_LINEAR); a=np.clip(f[...,3:],0,255)/255; o[...,:3]=o[...,:3]*(1-a)+np.clip(f[...,:3],0,255); o[...,3]=np.maximum(o[...,3],a[...,0]*255)   # premultiplied on black: closed shapes only
    B=cv2.getRotationMatrix2D((920,881),pitch,1); B[1,2]+=dy; B3=np.vstack([B,[0,0,1]])
    c=CAR_CARD; C3=np.array([[CS,0,CX],[0,CS,CY],[0,0,1.]]); cc=c.copy(); cut=int((700-CY)/CS); cc[cut:]=0; card and lay(cc,(B3@C3)[:2])
    D3=np.vstack([cv2.getRotationMatrix2D((1000,720),lean,1),[0,0,1]]); D3[1,2]+=abs(lean)*1.2; 
    b2=BODY.copy(); seat=b2.copy(); seat[(yy>line-4)|(xx<1100)]=0; lay(seat,B); lay(DONC,(B3@D3)[:2]); rest=b2; rest[(yy<=line-4)&(xx>=1100)&(xx<1330)]=0; lay(rest,B)
    for (cx,cy),q in zip(WC,WH_):
        R_=cv2.getRotationMatrix2D((WR+4,WR+4),roll,1); R_[:,2]+=[cx-WR-4,cy-WR-4]; lay(q,R_)
    al=o[...,3:]/255; o[...,:3]=np.where(al>.01,o[...,:3]/np.maximum(al,.01),0).clip(0,255); return o
# the cardboard sits where the painted one sat: heads on each other
ch=np.where(CARD0[...,3]>100); CX=1203-CS*(90+0)-0; CY=60-CS*20
def setcard():
    global CX,CY
    a=G[...,3]>120; top=np.where(a[:,1330:1420].any(1))[0][0]; right=np.where(a[150:330].any(0))[0][-1]; k=CARD0[...,3]>120; h=int((330-top)/CS); rr=np.where(k[int((150-top)/CS):h].any(0))[0][-1]
    CY=top-20*CS; CX=right-(90+rr)*CS
setcard(); print('card in car',CX,CY)
SC=.76; WB=1545; GX,GY=-185,WB-int(1018*.76)
DOOR0=door(True)
def shadow(im,off):
    m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(500+off),WB-6),(620,40),0,0,360,.55,-1); m=cv2.GaussianBlur(m,(0,0),10)[...,None]; im[:]=im*(1-m)+np.float32((30,8,10))*m
T0,T1,OFF=-.85,.35,1120
def car_off(t): return OFF*(np.clip((T1-t)/(T1-T0),0,1))**2
def pitch(t):
    if t<-.15: return 0
    if t<.35: return 2.6*sm(e(-.15,.3,t))
    u=t-.35; return 2.6*np.exp(-5*u)*np.cos(2*np.pi*2.1*u)
def lean(t):
    if t<-.1: return 0
    if t<.38: return 8*sm(e(-.1,.34,t))
    u=t-.38; return 8*np.exp(-3.2*u)*np.cos(2*np.pi*1.7*u)
DK=800/DS.shape[0]; DX=925
FLOOR=1482
def dadat(im,dn=0):
    D=im.copy(); warp(D,DS,[[DK,0,DX-DS.shape[1]*DK/2],[0,DK,FLOOR-800+dn]]); im[:FLOOR]=D[:FLOOR]           # he sinks behind the car's side, never in front of it
def shot_car(t,dad=False):
    """one clock for the end (t<0) and the beginning (t>0); plain depth: wall, guard, Dad, car"""
    im=DOOR0.copy(); put(im,GL,-20,575,1.06); off=car_off(t)
    if dad and t<-.16: dadat(im,640*sm(e(-.47,-.20,t))**1.0)
    shadow(im,off); c=carimg(pitch(t),lean(t),(off/(WR*SC))*57.3,0); warp(im,c,[[SC,0,GX+off],[0,SC,GY]]); return im
# ---- 1b
def dr(op):
    im=np.zeros((H,W,3),np.float32); im[:]=rd('d_00_facade.png')[...,:3]; lv=LV
    for l in (0,1):
        h_=lv[:,:540].copy() if l==0 else lv[:,540:].copy(); k=1-.80*op; jx=179 if l==0 else 901
        M=[[k,0,jx*(1-k)],[0,1,0]] if l==0 else [[k,0,jx*(1-k)+540*k],[0,1,0]]; h_[...,:3]*=1-.35*op; warp(im,h_,M)
    put(im,rd('d_02_canopy.png'),0,0); im[:470]=sign; return im
LV=rd('d_01_leaves.png'); LV[760:1000,462:618]=LV[520:760,462:618]
CARDT=np.zeros_like(CARDS); CARDT[20:20+CARD0.shape[0],90:90+CARD0.shape[1]]=CARD0; BW=CARD0.shape[1]*.24
def crp(sp):
    ys,xs=np.where(sp[...,3]>100); return (ys.min(),ys.max()+1,xs.min(),xs.max()+1)
def step(sp,ph,foot=18):
    """a marching step: one leg is lifted at a time"""
    h,w=sp.shape[:2]; rows=sp[int(h*.97),:,3]>100; xs=np.where(rows)[0]; mid=int((xs.min()+xs.max())/2); y=int(h*.66); o=sp.copy(); leg=np.s_[y:,:mid] if ph>0 else np.s_[y:,mid:]
    if ph==0: return o
    L=sp[leg].copy(); hh=L.shape[0]; sq=cv2.resize(L,(L.shape[1],hh-foot),interpolation=cv2.INTER_LINEAR); o[leg]=0; o[y:y+hh-foot, (slice(0,mid) if ph>0 else slice(mid,None))]=sq; return o
def slab(w,h):
    w=46
    s=np.zeros((h+20,w+20,4),np.uint8); cv2.rectangle(s,(8,8),(w+12,h+12),(92,146,200,255),-1); [cv2.line(s,(8+int((w+4)*f),8),(8+int((w+4)*f),h+12),(52,90,132,255),3) for f in (.36,.7)]; cv2.rectangle(s,(8,8),(w+12,h+12),(16,28,46,255),7,cv2.LINE_AA); return s.astype(np.float32)
CARE=None
def shot_1b(t):
    """t from the moment the car stands"""
    global CARE
    if CARE is None: CARE=carimg(card=False)
    op=so(e(.30,.65,t)); im=dr(op); put(im,PO0,0,0); fall=sm(e(.02,.34,t))                        # the rope is let down for the cardboard
    if fall<1: warp(im,RO,cv2.getRotationMatrix2D((148,1042),-72*fall,1-.6*fall))
    k=int(round(t*15)); gs=1.06
    come=so(e(0,.30,t)); lift=sm(e(.28,.66,t)); turn=sm(e(.66,.96,t)); back=sm(e(.92,1.75,t)); ph=[1,0,-1,0][(k//2)%4] if 0<back<1 else 0
    def grd(sp,x,y,s_,ang):
        h,w=sp.shape[:2]; M=cv2.getRotationMatrix2D((w*.5,h*1.),ang,s_); M[:,2]+=[x+w*s_/2-w*.5,y+h*s_-h]; warp(im,sp,M)
    gk=gs*(1-.30*back); x0=1110-310*come; gx=x0+(430-x0)*back; gy=575+(1350-GR.shape[0]*gs*.70-575)*back
    c0=SC*CS; cA=GX+SC*CX+c0*CARDT.shape[1]/2; yA=GY+SC*CY                       # exactly where it sat in the car
    ck=(c0+.12*lift)*(1-.30*back); hx=gx+18*gk; cB=640; cy=yA+(470-yA)*lift; cy=cy+(gy-575)*.75+ (30*back)
    flat=max(.13,abs(np.cos(turn*np.pi/2))); cc=(cA+(cB-cA)*lift)*(1-turn)+(hx-40*ck)*turn
    grd(step(GR,ph),gx,gy,gk,-4*np.sin(np.pi*e(.25,.7,t)))
    h,w=CARDT.shape[:2]; src=CAR_CARD if turn<.6 else CARDT; hh_,ww_=src.shape[:2]
    if turn>.6: q=sm(e(.3,.9,turn)); warp(im,slab(46,int(CARD0.shape[0]*.93)),[[ck*max(q,.5),0,cc+BW*ck*flat-32*ck],[0,ck,cy+40*ck]])
    M=cv2.getRotationMatrix2D((ww_/2,hh_/2),-7*lift*(1-turn),1); S_=np.array([[ck*flat,0,cc-ww_/2*ck*flat],[0,ck,cy],[0,0,1]]); warp(im,src,(S_@np.vstack([M,[0,0,1]]))[:2])
    hh=poly(g,[HR]); y0,y1,x0_,x1=crp(poly(g,[BR,HR]))
    if lift>.35: warp(im,hh[y0:y1,x0_:x1],[[gk,0,gx],[0,gk,gy]])                  # his hand over the board's edge
    bow=7*np.sin(np.pi*e(.45,1.05,t)); h,w=GL.shape[:2]; M=cv2.getRotationMatrix2D((w*.5,h*1.),-bow,1.06); M[:,2]+=[-20+w*1.06/2-w*.5,575+h*1.06-h]; warp(im,GL,M)
    shadow(im,0); warp(im,CARE,[[SC,0,GX],[0,SC,GY]]); return im
PO0=rd('d_03_posts.png')
# ---- 1c
q=crop(RO); HOOK=q[:int(q.shape[0]*.42),-108:].copy(); z_=(HOOK[...,2]-HOOK[...,1]>70)&(np.mgrid[:HOOK.shape[0],:108][1]<40); HOOK[z_,3]=0; cv2.imwrite('hook.png',HOOK)
def shot_1c(t):
    im=street(700); k=int(round(t*15)); u=so(e(0,.42,t)); hop=abs(np.sin(np.pi*e(0,.42,t)*2))*16; s=1.0+.12*u; hit=e(.50,.56,t); jolt=-26*np.exp(-9*max(t-.52,0))*(t>=.52)
    fx,fy=440+520*.56,610+STAND.shape[0]*1.12; M=cv2.getRotationMatrix2D((260,STAND.shape[0]),(-3*np.exp(-7*max(t-.52,0))*(t>=.52)),s); M[:,2]+=[fx-260,fy-STAND.shape[0]-hop+jolt*.3-60*(1-u)]; warp(im,STAND,M)
    put(im,PO,(W-W*1.16)/2,60,1.16)
    if t>=.52:
        w_=1+.55*np.exp(-7*(t-.52))*np.cos(2*np.pi*4*(t-.52)); warp(im,RO,[[1.16,0,-86.4],[0,1.16*w_,60+1269*(1-w_)-60*(1-w_)]])
    else:
        v=sm(e(.18,.52,t)); a=np.array((85,1269.)); hx,hy=478,1232; b=np.array((hx+(960-hx)*v,hy+(1263-hy)*v-130*np.sin(np.pi*v))); c=(a+b)/2+np.array((0,230-90*v)); tt=np.linspace(0,1,50)[:,None]; q=(1-tt)**2*a+2*(1-tt)*tt*c+tt*tt*b; q=np.int32(q*16)
        cv2.polylines(im,[q],False,(14,6,50),40,cv2.LINE_AA,4); cv2.polylines(im,[q],False,(44,24,132),27,cv2.LINE_AA,4); ROPEND=b
    guard(im)
    if t<.52: warp(im,HOOK,[[1.16,0,ROPEND[0]-14],[0,1.16,ROPEND[1]-42]])          # the brass end lies on his palm, then flies to the post
    return im
# ---- 5c, 6b
SIP=rd('dad_sip.png')
def shot_5c(t):
    im,tb,m=club(.5); d=26*sm(e(.35,.6,t)); sp=SIP if t<.40 else CUP; put(im,sp,-240,330+d+(14 if .40<=t<.47 else 0),1.55); return im
PP=felt.copy(); put(PP,PA,-60,250,1.78,ang=-5)
def shot_6b(t):
    im=PP.copy(); u=e(.0,.40,t-.20); a=(1-so(min(u*1.15,1))); b=1-u*u if u<1 else 0; dx,dy=-700*a,-150*b
    if t>=.60: dy=-10*np.exp(-14*(t-.60))*abs(np.cos(30*(t-.6)))
    gap=max(-dy,0); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(652+dx+gap*.25),1000),(int(130+gap*.1),36),0,0,360,1,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),6+gap*.03)[...,None]*.5*(1-min(gap/700,.8)); im=im*(1-m)+np.float32((30,24,20))*m
    o=np.float32((dx,dy)); P=np.float32([(283,1180),(-76,2250),(-900,2250),(-900,1300),(20,1130)])+o; cv2.fillPoly(im,[np.int32(P)],SLV); cv2.polylines(im,[np.int32(P)],True,(20,10,26),13,cv2.LINE_AA); warp(im,HC2,[[1.75,0,-155+dx],[0,1.75,665+dy]]); return im
q=HC[int(HC.shape[0]*.80):int(HC.shape[0]*.86)]; q=q[q[...,3]>240][:,:3]; SLV=tuple(np.median(q,0).tolist()); print('sleeve',SLV)
HC2=HC.copy(); q=HC2; sk_=(q[...,2]>190)&(q[...,2]-q[...,0]>45); sk_[:,:470]=False; sk_[140:]=False; q[cv2.dilate(sk_.astype(np.uint8),np.ones((3,3)))>0,3]=0
core=((((q[...,2]>165)&(q[...,2]-q[...,0]>28)&(q[...,1]>115))|(q[...,:3].min(2)>150))&(q[...,3]>150)).astype(np.uint8); core[138:220,146:212]=1; core=cv2.morphologyEx(core,cv2.MORPH_OPEN,np.ones((3,3))); core=cv2.morphologyEx(cv2.copyMakeBorder(core,20,20,20,20,0),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)))
fing=core.copy(); fing[:,285:]=0; core=core|cv2.morphologyEx(cv2.copyMakeBorder(fing,40,40,40,40,0),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41)))[40:-40,40:-40]; n_,l_,st_,_=cv2.connectedComponentsWithStats(core); core=np.isin(l_,[i for i in range(1,n_) if st_[i,4]>900]).astype(np.uint8); cs_,_=cv2.findContours(core,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fil=np.zeros_like(core); cv2.drawContours(fil,cs_,-1,1,-1)
big=cv2.copyMakeBorder(q,20,20,20,20,cv2.BORDER_REPLICATE); rim_=cv2.GaussianBlur(cv2.dilate(fil,cv2.getStructuringElement(2,(11,11))).astype(np.float32),(0,0),1.); in_=cv2.GaussianBlur(fil.astype(np.float32),(0,0),.8)[...,None]; HC2=np.dstack([big[...,:3]*in_+np.float32((14,8,22))*(1-in_),rim_*255])
# ---- 8a
def shot_8a(t):
    im=street(700); ds=1150/DS.shape[0]; put(im,DS,750-DS.shape[1]*ds/2,612,ds); put(im,PO,-86.4,60,1.16); w_=1+.5*np.exp(-7*t)*np.cos(2*np.pi*4*t); warp(im,RO,[[1.16,0,-86.4],[0,1.16*w_,60+1209*(1-w_)]]); put(im,MGS,-95,515,1.); star(im,182,774,1.03); return im
def frames():
    fps=30
    for i in range(36): yield '1a',i,shot_car(i/fps)
    for n,f,N in (('1b',shot_1b,54),('1c',shot_1c,36),('5c',shot_5c,24),('6b',shot_6b,42),('8a',shot_8a,27)):
        for i in range(0,N,2):
            im=f(i/fps); yield n,i,im; yield n,i+1,im
    for i in range(-38,0):
        t=i/fps
        if i<-26: yield '8b',i,shot_car(T0,True)
        else: yield '8b',i,shot_car(t,True)
if __name__=='__main__':
    p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 540x960 -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart /home/claude/out/E10_judesio_bandymas.mp4'.split(),stdin=subprocess.PIPE); n=0; log=[]
    for nm,i,im in frames(): p.stdin.write(cv2.resize(im.clip(0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA).tobytes()); log.append(nm); n+=1
    p.stdin.close(); p.wait(); print(n,n/30,{k:log.index(k) for k in dict.fromkeys(log)})
