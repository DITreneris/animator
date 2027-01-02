import cv2,numpy as np,cairo
W,H=1080,1920
rd=lambda f:cv2.imread(f,-1).astype(np.float32)
def greenkey(im,lo=20):
    im=im.astype(np.float32); b,g,r=[im[...,i] for i in range(3)]; mx=np.maximum(r,b); a=np.clip(1-(g-mx-lo)/110,0,1); o=im.copy(); o[...,1]=np.where(a<1,np.minimum(g,mx),g); return np.dstack([o,a*255])
def put(im,sp,x,y,s=1.,flip=False,ang=0):
    """x,y: where the sprite's top left lands"""
    q=sp[:,::-1] if flip else sp; h,w=q.shape[:2]; p=q.copy(); p[...,:3]*=p[...,3:]/255
    M=cv2.getRotationMatrix2D((w/2,h/2),ang,s); M[:,2]+=[x-(w/2-w*s/2)-0,y-(h/2-h*s/2)-0]; 
    f=cv2.warpAffine(p,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); a=np.clip(f[...,3:],0,255)/255; im[:]=im*(1-a)+np.clip(f[...,:3],0,255); return im
def crop(sp):
    ys,xs=np.where(sp[...,3]>100); return sp[ys.min():ys.max()+1,xs.min():xs.max()+1]
# ---- people
DON={n:rd('don_%s.png'%n) for n in ('points','sneak','coin','palm')}
# the sneaking Don's own rope goes: ours hangs on the posts
g=greenkey(cv2.imread('carry.png'),8)
def poly(sp,pts): m=np.zeros(sp.shape[:2],np.uint8); [cv2.fillPoly(m,[np.int32(p)],1) for p in pts]; o=sp.copy(); o[...,3]*=m; return o
BL=[(60,60),(440,60),(440,280),(430,300),(466,500),(466,610),(470,941),(60,941)]; HL=[(400, 505), (455, 537), (465, 544), (466, 549), (478, 548), (480, 565), (488, 574), (500, 578), (504, 586), (514, 584), (528, 580), (541, 579), (548, 585), (546, 594), (528, 604), (508, 612), (480, 611), (452, 598), (445, 602), (430, 598), (400, 584)]
BR=[(830,60),(830,262),(853,277),(872,291),(886,318),(886,338),(871,400),(879,416),(878,432),(868,507),(860,543),(890,610),(820,941),(1200,941),(1200,60)]; HR=[(860,543),(848,549),(849,553),(836,551),(822,562),(806,565),(797,574),(797,580),(785,583),(771,580),(767,588),(772,600),(800,614),(840,612),(866,598),(880,610),(900,600),(900,540)]
z=g[575:625,490:560]; br=(z[...,2]-z[...,0]>60)&(z[...,2]<215)&(z[...,1]<165); z[br,:3]=(12,6,22)          # what is left of the armchair's leg at his fingers
GL=crop(poly(g,[BL,HL])); GR=crop(poly(g,[BR,HR]))
CARD=np.load('card.npz')['arr_0']; CARD=crop(CARD)
def board(c,t=30,stand=False):
    """a thick kraft edge on its right side and, when it is carried, the folded-out stand behind it"""
    h,w=c.shape[:2]; P=90; a=np.zeros((h+P,w+2*P),np.uint8); a[20:20+h,P:P+w]=(c[...,3]>120)*255; o=np.zeros((h+P,w+2*P,4),np.float32); hh,ww=a.shape
    if stand:
        p=np.int32([(P+int(w*.60),int(h*.56)),(P+int(w*.97),int(h*1.0)),(P+int(w*.60),int(h*1.0))]); z=np.zeros((hh,ww,4),np.uint8); cv2.fillPoly(z,[p],(70,112,160,255),cv2.LINE_AA); cv2.polylines(z,[p],True,(16,28,46,255),8,cv2.LINE_AA); o=z.astype(np.float32)
    ext=np.zeros_like(a)
    for i in range(t): ext=np.maximum(ext,cv2.warpAffine(a,np.float32([[1,0,i],[0,1,i*.25]]),(ww,hh)))
    rim=cv2.dilate(ext,np.ones((7,7))); al=rim[...,None]/255.; col=np.zeros((hh,ww,3),np.float32); col[:]=(16,28,46); e=ext[...,None]/255.; col=col*(1-e)+np.float32((92,146,200))*e
    for f in (.36,.7):                                             # the layers of the board
        q=cv2.warpAffine(a,np.float32([[1,0,t*f],[0,1,t*f*.25]]),(ww,hh)); ed=cv2.dilate(q,np.ones((3,3)))-q; col[ed>100]=(52,90,132)
    o[...,:3]=o[...,:3]*(1-al)+col*al; o[...,3]=np.maximum(o[...,3],rim); A=c[...,3:]/255; v=o[20:20+h,P:P+w]; v[...,:3]=v[...,:3]*(1-A)+c[...,:3]*A; v[...,3]=np.maximum(v[...,3],c[...,3]); return o
CARD0=CARD; CARDS=board(CARD0,30,True); CARD=board(CARD0,24)
MGR=cv2.imread('look_club_manager_1-4.png'); mh,mw=MGR.shape[0]//2,MGR.shape[1]//2
def unbg(q,t=40):
    q=q.astype(np.float32); bg=np.median(q[:14].reshape(-1,3),0); near=(np.abs(q-bg).sum(2)<t).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(near); b=np.zeros_like(near)
    for i in range(1,n):
        if s[i,0]<=1 or s[i,1]<=1 or s[i,0]+s[i,2]>=q.shape[1]-1 or s[i,1]+s[i,3]>=q.shape[0]-1: b|=(l==i).astype(np.uint8)
    a=1-b; n,l,s,_=cv2.connectedComponentsWithStats(a); k=1+np.argmax(s[1:,4]); a=cv2.erode((l==k).astype(np.uint8),np.ones((3,3))); return crop(np.dstack([q,cv2.GaussianBlur(a.astype(np.float32),(0,0),.8)*255]))
MAN=unbg(MGR[mh+6:2*mh-6,6:mw-6].copy()); 
q=cv2.resize(cv2.imread('father_library_A_business.png'),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); c=q.shape[0]//4; KEYS=unbg(q[3*c+15:4*c-15,15:c-15]); 
q=cv2.resize(cv2.imread('father_library_D_basic.png'),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); c=q.shape[0]//4; q=cv2.resize(cv2.imread('father_library_W_walk.png'),None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); c=q.shape[0]//4; DAD=unbg(q[3*c+20:int(3.955*c),c+20:2*c-20])
MOB=crop(rd('mob.png')); z=MOB[330:]; z[z[...,:3].min(2)>185,3]=0
# ---- places
sign=cv2.imread('E10_pagrindinis_kadras.png')[:470]
def door(open_=False,rope=True):
    im=np.zeros((H,W,3),np.float32)
    for n in ['00_facade','01_leaves','02_canopy']+(['03_posts','04_rope'] if rope else []):
        q=rd('d_%s.png'%n); put(im,q if q.shape[2]==4 else np.dstack([q,np.full(q.shape[:2],255.)]),0,0) if n!='00_facade' else im.__setitem__(slice(None),q[...,:3])
    full=cv2.imread('door.png').astype(np.float32); full[760:1000,462:618]=full[520:760,462:618]
    if rope: im=full.copy()
    else: im[1340:]=np.where(np.abs(full[1340:]-im[1340:]).sum(2,keepdims=True)>0,im[1340:],im[1340:])
    im[:470]=sign
    return im
def street(vx=640):
    s=cv2.imread('street0.png'); s[424:466,842:1056]=(70,40,34); s[440:450,842:1056]=(52,28,24)          # his office's sign would read behind the heads
    k=1.8; s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); x=int(948*k-vx); s=s[:1920,x:x+W].astype(np.float32); return cv2.GaussianBlur(s,(0,0),2.5)*.78
PO=rd('d_03_posts.png'); RO=rd('d_04_rope.png'); print('posts',crop(PO).shape,'rope',crop(RO).shape)
def rope(im,dy=0,s=1.): put(im,PO,(W-W*s)/2,dy,s); put(im,RO,(W-W*s)/2,dy,s); return im
def shade(im,x,y,rx,ry=16): o=im.copy(); cv2.ellipse(o,(int(x),int(y)),(int(rx),ry),0,0,360,(25,10,8),-1,cv2.LINE_AA); im[:]=im*.5+cv2.GaussianBlur(o,(0,0),5)*.5
K0=KEYS[652:850,205:366].copy(); b,gg,r=[K0[...,i] for i in range(3)]; coat=((r-gg>38)&(r-b>30)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(1-coat); k=1+np.argmax(st[1:,4]); K0[...,3]=cv2.GaussianBlur(cv2.erode((l==k).astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.9)*255; KEY=crop(K0)
# the star Don with both arms down: the left half of one drawing, the right half of the other (the same body)
A,B=DON['coin'],DON['palm']; n=min(A.shape[0],B.shape[0]); STAND=np.zeros((n,520,4),np.float32); ca,cb=251,221; c0=255
STAND[:,c0-ca:c0]=A[:n,:ca]; w_=min(B.shape[1]-cb,520-c0); STAND[:,c0:c0+w_]=B[:n,cb:cb+w_]
hd=np.s_[0:352]; STAND[hd]=0; STAND[hd][:,c0-cb:c0-cb+B.shape[1]]=B[hd]                       # one head, whole
# the manager is the same man: the star's head with its curl and glasses on the manager's body
MAN=MAN[:,::-1].copy(); MS=3.; BM=cv2.resize(MAN,None,fx=1.75,fy=1.75,interpolation=cv2.INTER_CUBIC)
hm=BM[...,3]>100; rows=np.where(hm.any(1))[0]; top=rows[0]; xs=np.where(hm[top+150])[0]; print('head',BM.shape,top,xs.min(),xs.max())
MGS=np.zeros((1400,800,4),np.float32); oy=120; MGS[oy:oy+BM.shape[0],60:60+BM.shape[1]]=BM
DAD[...,3]=cv2.erode(DAD[...,3],np.ones((5,5)))
def star(im,cx,cy,k):
    """the star's curl and gold glasses on the manager: the same man"""
    P_=DON['palm']; q=np.zeros_like(P_); q[2:86,200:280]=P_[2:86,200:280]; z=P_[168:290,62:378].copy(); sk=np.median(P_[300:312,200:240,:3].reshape(-1,3),0)
    near=(np.abs(z[...,:3]-sk).sum(2)<55)&(z[...,3]>200); m=(1-near.astype(np.uint8)); grey=(np.ptp(z[...,:3],axis=2)<22)&(z[...,2]>95)&(z[...,2]<200); m[grey]=0; n,l,st,_=cv2.connectedComponentsWithStats(m*(z[...,3]>120).astype(np.uint8)); k_=1+np.argmax(st[1:,4]); mm=(l==k_).astype(np.uint8)
    f=mm.copy(); cs,_=cv2.findContours(mm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(f,cs,-1,1,-1); gap=near&(f>0); f[gap]=0; z[...,3]*=cv2.GaussianBlur(f.astype(np.float32),(0,0),.6); q[168:290,62:378]=z
    put(im,q,cx-227*k,cy-217*k,k)
CUP=rd('dad_hold_full.png')
def dadstand():
    """the walk sheet's body with the rig's own sharp head; he looks to our left"""
    k=DAD.shape[0]; q=cv2.resize(DAD,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(q,(0,0),3); q[...,:3]=np.clip(q[...,:3]*1.7-b[...,:3]*.7,0,255)
    a=q[...,3]>120; rows=np.where(a.any(1))[0]; r=rows[0]+int(.16*q.shape[0]); xs=np.where(a[r])[0]; w1=xs.max()-xs.min(); x1=(xs.max()+xs.min())/2
    hd=CUP[:620].copy(); hd[560:]*=1; A=hd[...,3]>120; r2=330; x2=np.where(A[r2])[0]; w2=x2.max()-x2.min(); f=w1/w2; m=np.ones(hd.shape[:2],np.float32); 
    yy,xx=np.mgrid[:hd.shape[0],:hd.shape[1]]; c2=(x2.max()+x2.min())/2; chin=598-np.abs(xx-c2)*.55; m[yy>chin]=0; hd[...,3]*=m
    out=np.zeros((q.shape[0]+60,q.shape[1]+40,4),np.float32); out[60:,20:20+q.shape[1]]=q; h2=cv2.resize(hd,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
    ty=60+rows[0]; X=int(20+x1-c2*f); pad=np.zeros_like(out); y0=max(ty-int(0),0); hh=min(h2.shape[0],out.shape[0]-y0); x0=max(X,0); ww=min(h2.shape[1]-(x0-X),out.shape[1]-x0); pad[y0:y0+hh,x0:x0+ww]=h2[:hh,x0-X:x0-X+ww]
    al=pad[...,3:]/255; out[...,:3]=out[...,:3]*(1-al)+pad[...,:3]*al; out[...,3]=np.maximum(out[...,3],pad[...,3]); return crop(out)
DS=dadstand(); print('DS',DS.shape)
S={}
def hands(im,x,top,gs,ps): hh=poly(g,[ps[1]]); ys,xs=np.where(poly(g,ps)[...,3]>100); put(im,hh[ys.min():ys.max()+1,xs.min():xs.max()+1],x,top,gs)
def guard(im,x=-135,y=500,s=1.5): put(im,GL,x,y,s)
R=lambda im,dy=60: rope(im,dy,1.16)
# 1a with a guard of full size
car=greenkey(cv2.imread('g1_1920.png')); im=door(True); put(im,GL,-20,575,1.06)
m=np.zeros((H,W),np.float32); cv2.ellipse(m,(500,1428),(620,42),0,0,360,.55,-1); m=cv2.GaussianBlur(m,(0,0),10)[...,None]; im[:]=im*(1-m)+np.float32((30,8,10))*m
put(im,car,-185,1432-int(1018*.76),.76); S['1a']=im
# 1b
im=door(rope=False); gs=1.06; top=590; rx=1080-10-GR.shape[1]*gs; cs=.86
put(im,GL,10,top,gs); put(im,GR,rx,top,gs); put(im,CARDS,540-CARDS.shape[1]*cs/2,top-150,cs,ang=-7); hands(im,10,top,gs,[BL,HL]); hands(im,rx,top,gs,[BR,HR]); S['1b']=im
im=street(700); put(im,STAND,440,610,1.12); R(im); guard(im); S['1c']=im
im=street(700); put(im,DON['points'],540,610,1.12); R(im); guard(im); S['2']=im
def coin(im,cx,cy,a,flat=.62,ang=12):
    for f,c_ in ((1,(14,6,40)),(.86,(30,190,245)),(.61,(20,150,215)),(.5,(40,205,252))): cv2.ellipse(im,(int(cx),int(cy)),(int(a*f),int(a*f*flat)),ang,0,360,(*c_,255),-1,cv2.LINE_AA)
# 3a: his rope reaches our two posts
im=street(640); put(im,PO,-86,60,1.16); D=DON['sneak']; dx,dy,ds=440,690,.98; c=(52,43,160)
ys=np.where(D[:,8,3]>200)[0]; yl=dy+ds*ys.mean(); tl=ds*len(ys); ys=np.where(D[:,-9,3]>200)[0]; yr=dy+ds*ys.mean()
def bez(p,w):
    t=np.linspace(0,1,50)[:,None]; p=np.array(p,float); q=(1-t)**2*p[0]+2*(1-t)*t*p[1]+t*t*p[2]; q=np.int32(q*16)
    cv2.polylines(im,[q],False,(14,6,50),int(w),cv2.LINE_AA,4); cv2.polylines(im,[q],False,c,int(w-16),cv2.LINE_AA,4)
bez([(dx+14,yl),(dx-130,yl+10),(66,1190)],tl); bez([(dx+ds*D.shape[1]-14,yr),(1010,yr+150),(1046,1190)],tl)
put(im,D,dx,dy,ds); put(im,MOB,-18,640,1.62); 
for q_ in (0,22,-22): cv2.line(im,(546+q_,1236+abs(q_)),(546+q_,1276+abs(q_)//2),(235,245,250),7,cv2.LINE_AA)
coin(im,546,1318,34,.9); S['3a']=im
im=street(700); put(im,DON['coin'],470,610,1.12); R(im); guard(im); S['3b']=im
# 7a close: his palm, the coin, the keys in the air
im=street(600); im[:]=cv2.GaussianBlur(im,(0,0),9); k=3.5; X,Y=20,1120-int(600*k); put(im,DON['palm'],X,Y,k)
cx,cy=X+int(150*k),Y+int(601*k); p=lambda f:int(f)
coin(im,cx-95,cy+2,66)
rg=(cx+150,cy-52); cv2.ellipse(im,rg,(64,44),-14,0,360,(14,8,30),30,cv2.LINE_AA); cv2.ellipse(im,rg,(64,44),-14,0,360,(205,210,215),15,cv2.LINE_AA)
put(im,KEY,cx+18-KEY.shape[1]/2*1.5,cy-22-KEY.shape[0]/2*1.5,1.5,ang=-72)
S['7a']=im
im=street(300); put(im,KEYS,-90,640,1.46); S['7b']=im
im=street(700); ds=1150/DS.shape[0]; put(im,DS,750-DS.shape[1]*ds/2,612,ds); R(im); put(im,MGS,-95,515,1.); star(im,182,774,1.03); S['8a']=im
S['7c']=(lambda im:put(im,DS,540-DS.shape[1]*1.55/2*1830/DS.shape[0]/1.55*1.,560,1830/DS.shape[0]))(street(300))
import importlib,re
FR=cv2.imread('ck_front.jpg'); K=1.2
def club(dark=.62,bare=False,tx=0):
    f=cv2.resize(FR,(int(W*K),int(H*K)),interpolation=cv2.INTER_AREA).astype(np.float32); x=(f.shape[1]-W)//2+tx; y=384; r=f[y:y+H,x:x+W]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); a,b=TB; edge=(a+(b-a)*((((xx+x)/K)-540)/540)**2)*K-y; m=np.clip(yy-edge+.5,0,1)[...,None]
    return r*dark,r*min(1,dark*1.35),m
TB=eval(re.search(r'TABLE=.*?"front":(\([^)]*\))',open('ck_club_kit.py').read()).group(1)); print('table',TB)
WH=crop(rd('ck_glass_whisky.png'))
def full(w):                                                        # the same glass, filled to the brim
    w=w.copy(); hsv=w[...,2]-w[...,0]; am=(hsv>70)&(w[...,3]>200); ys,xs=np.where(am); col=np.median(w[am][:,:3],0); h,wd=w.shape[:2]; y0=int(h*.17); y1=ys.min()+14; lo=hi=0
    for y in range(y0,y1):
        row=w[y]; li=np.where((row[:,:3].sum(1)>480)&(row[:,3]>200))[0]
        if len(li)>10: lo,hi=li.min()+5,li.max()-4
        w[y,lo:hi,:3]=col
    return w
WF=full(WH)
def scene(glass=True):
    im,t,m=club(); put(im,CARD,-105,400,1.0); put(im,CUP,335,385,.80); im=im*(1-m)+t*m
    if glass: put(im,WF,232,1225,215/WF.shape[0])
    return im
S['4']=scene()
def sad(drop=34,tilt=7):
    P_=DON['palm']; yy,xx=np.mgrid[:P_.shape[0],:P_.shape[1]]; cx,cy=222,219; hm=((xx-cx)**2+(yy-cy)**2<146**2)|(yy<285); h_=P_.copy(); h_[~hm]=0
    sk=np.median(h_[296:300,150:175,:3].reshape(-1,3),0); cv2.rectangle(h_,(176,288),(268,324),(*sk.tolist(),255),-1); cv2.ellipse(h_,(222,322),(27,15),0,205,335,(8,8,38,255),6,cv2.LINE_AA)
    b=P_.copy(); b[hm]=0; h_[...,:3]*=h_[...,3:]/255; M=cv2.getRotationMatrix2D((cx,cy),tilt,1); M[1,2]+=drop; f=cv2.warpAffine(h_,M,(P_.shape[1],P_.shape[0]),flags=cv2.INTER_CUBIC); a=np.clip(f[...,3:],0,255)/255
    b[...,:3]=b[...,:3]*(1-a)+np.clip(f[...,:3],0,255); b[...,3]=np.maximum(b[...,3],a[...,0]*255); coin(b,151,611,27); return b
SAD=sad()
# 5a what Dad sees through the open door: one coin
o=street(600); put(o,SAD,285,640,1.12); rope(o,90,1.16); im,t,m=club(.34); im=cv2.GaussianBlur(cv2.resize(im[300:900],(W,H)),(0,0),14)*.8; x0,x1,y0=150,930,300
im[y0:,x0:x1]=o[y0:,x0:x1]
for p,q_,c_,wd in (((x0,H),(x0,y0),(30,60,96),34),((x1,H),(x1,y0),(30,60,96),34),((x0-17,y0),(x1+17,y0),(30,60,96),34)): cv2.line(im,p,q_,(12,8,16),wd+12); cv2.line(im,p,q_,c_,wd)
S['5a']=im
# 5b what sits beside him: a full glass
im,t,m=club(.62); put(im,CARD,-45,206,1.72); im=im*(1-m)+t*m; put(im,WF,500,1150,340/WF.shape[0]); S['5b']=im
# 5c Dad: the cup he does not drink from, his head a little lower
im,t,m=club(.5); put(im,CUP,-240,330,1.55); S['5c']=im
# 6a the keys come off her application
def paper(w=620):
    import cairo
    h=int(w*1.3); sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w+40,h+40); c=cairo.Context(sf); c.translate(20,20); c.rectangle(0,0,w,h); c.set_source_rgb(.985,.965,.90); c.fill_preserve(); c.set_source_rgb(.10,.05,.07); c.set_line_width(9); c.stroke()
    c.select_font_face('Inter',0,1); c.set_font_size(w*.108); t='CLUB MANAGER'; e=c.text_extents(t); c.move_to(w/2-e.width/2-e.x_bearing,w*.17); c.show_text(t)
    c.set_source_rgb(.72,.66,.60); c.set_line_width(w*.022); c.set_line_cap(1)
    for i_,l_ in enumerate((.86,.70,.86,.55)): c.move_to(w*.12,w*(.98+.085*i_)); c.line_to(w*l_,w*(.98+.085*i_)); c.stroke()
    sf.flush(); p_=np.ndarray((h+40,w+40,4),np.uint8,sf.get_data()).astype(np.float32).copy(); p_[...,:3]*=255/np.maximum(p_[...,3:],1)
    f=cv2.imread('sofl.png')[10:248,122:382].astype(np.float32); f=cv2.resize(f,None,fx=w*.66/260,fy=w*.66/260,interpolation=cv2.INTER_CUBIC); cream=(f[...,2]>225)&(f[...,1]>205)&(f[...,0]>170)&(f[...,0]<222); cream[:int(f.shape[0]*.60)]=False; f[cream]=(52,46,48)
    bg=(np.abs(f-np.array([222,208,205])).sum(2)<50); f[bg]=(176,196,120)
    X,Y_=20+int(w*.17),20+int(w*.25); p_[Y_:Y_+f.shape[0],X:X+f.shape[1],:3]=f; cv2.rectangle(p_,(X,Y_),(X+f.shape[1],Y_+f.shape[0]),(18,10,26,255),7,cv2.LINE_AA); return p_
PA=paper()
im,t,m=club(.5); put(im,KEYS,60,150,1.28); im=im*(1-m)+t*m; fl=im[1330:].copy()
put(im,PA,235,1185,.92,ang=-5); S['6a']=im
# 6b close: the cup lands on her face
felt=np.zeros((H,W,3),np.float32); felt[:]=(58,98,30); cv2.ellipse(felt,(540,2500),(1500,2300),0,0,360,(74,116,40),-1); im=felt.copy()
put(im,PA,-60,250,1.78,ang=-5)
HP=[(128,680),(200,640),(290,638),(345,675),(372,690),(384,657),(530,657),(528,760),(502,808),(450,818),(402,808),(375,778),(335,765),(332,822),(300,834),(285,875),(268,885),(264,912),(238,935),(170,1115),(100,1152),(8,1060),(30,1005),(80,890),(72,780),(88,740)]
hc=poly(CUP,[HP]); yy,xx=np.mgrid[:hc.shape[0],:hc.shape[1]]; coat=(xx>318)&(xx<384)&(yy>690)&(yy<790)&(hc[...,2]-hc[...,0]>35)&(hc[...,2]<150); hc[coat,3]=0; gold=(xx>440)&(yy<664)&(hc[...,0]<120)&(hc[...,2]>120); hc[gold,3]=0; HC=crop(hc)
sh=im.copy(); cv2.ellipse(sh,(700,1085),(210,60),0,0,360,(30,24,20),-1,cv2.LINE_AA); put(im,HC,-120,700,1.75); S['6b']=im
for k_,v in S.items(): cv2.imwrite('s_%s.png'%k_,v.clip(0,255).astype(np.uint8))
t=[cv2.resize(S[k_].clip(0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA) for k_ in ('4','5a','5b','5c','6a','6b','3a','8a','7c')]+[np.zeros((640,360,3),np.uint8)]
cv2.imwrite('chk.png',np.vstack([np.hstack(t[:5]),np.hstack(t[5:10])]))
