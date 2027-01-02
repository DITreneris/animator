"""E10: a real place. wall, pavement, kerb, road; night light. world = the old 1080 frame, seen from further back"""
from motion import *
VW,VH=1300,2311; OX,OY=110,150; VS=W/VW
KT,KF,KB=1512,1532,1572                                   # kerb: top edge of the stone, its front edge, where it meets the road
def L(c,a,b,col,w): cv2.line(c,tuple(map(int,a)),tuple(map(int,b)),col,w,cv2.LINE_AA)
def glow(c,cx,cy,rx,ry,col,k,bl=40,poly=None):
    """light: added, never painted"""
    m=np.zeros(c.shape[:2],np.float32)
    if poly is None: cv2.ellipse(m,(int(cx+OX),int(cy+OY)),(int(rx),int(ry)),0,0,360,1,-1)
    else: cv2.fillPoly(m,[np.int32([(x+OX,y+OY) for x,y in poly])],1)
    c+=cv2.GaussianBlur(m,(0,0),bl)[...,None]*np.float32(col)*k
def wall(op=0.):
    """the front of the club without people, posts and ground, on the wide canvas"""
    im=dr(op); im=im[:1352]; c=cv2.copyMakeBorder(im,OY,0,OX,VW-OX-W,cv2.BORDER_REFLECT_101); 
    br=im[420:1352,0:60].copy(); lft=np.hstack([br[:,::-1],br])[:,-OX:] if 0 else None
    o=np.zeros((VH,VW,3),np.float32); o[:c.shape[0]]=c
    for x0,x1 in ((0,OX),(OX+W,VW)): o[OY+120:OY+500,x0:x1]=o[OY+480:OY+860,x0:x1]      # bricks beside the canopy, not its mirror
    return o
def ground(c):
    y0=1352+OY; G0=np.float32((92,70,66)); yy=np.arange(VH,dtype=np.float32)
    c[y0:KT+OY]=G0*np.linspace(.78,1.12,KT+OY-y0)[:,None,None]
    vx,vy=540+OX,700+OY                                      # every joint runs to one point
    ink=(40,26,26)
    for x in range(-700,2000,190):
        t0=(y0-vy)/(KT+OY-vy); L(c,(vx+(x-540)*t0,y0),(vx+(x-540),KT+OY),ink,3)
    for y in (1392,1444): L(c,(0,y+OY),(VW,y+OY),ink,3)
    L(c,(0,y0),(VW,y0),(22,14,18),7)
    # kerb: light top, dark face, its shadow in the gutter
    c[KT+OY:KF+OY]=(150,126,120); c[KF+OY:KB+OY]=np.float32((96,76,72))*np.linspace(1,.72,KB-KF)[:,None,None]
    for x in range(-60,1400,230): L(c,(x+OX,KT+OY),(x+OX+4,KB+OY),ink,4)
    for y,w_ in ((KT,5),(KF,3),(KB,7)): L(c,(0,y+OY),(VW,y+OY),ink,w_)
    a=c[KB+OY:]; a[:]=np.float32((58,36,30))*np.linspace(.62,1.08,a.shape[0])[:,None,None]
    c[KB+OY+4:KB+OY+30]*=np.linspace(.62,1,26)[:,None,None]
    rng=np.random.RandomState(4)
    for _ in range(260):                                      # grit, larger toward us
        y=rng.uniform(KB+16,VH-OY); k=(y-KB)/600; cv2.ellipse(c,(int(rng.uniform(0,VW)),int(y+OY)),(int(2+7*k),int(1+2*k)),0,0,360,(74,50,42) if rng.rand()<.6 else (40,24,20),-1,cv2.LINE_AA)
    for x in (-330,90,510,930,1350):                          # the road's middle line, in perspective with the joints
        p=[(x,1905),(x+250,1905),(x+262,1938),(x-14,1938)]; cv2.fillPoly(c,[np.int32([(a_+OX,b+OY) for a_,b in p])],(150,186,196),cv2.LINE_AA)
    gx=985+OX; cv2.rectangle(c,(gx,KB+OY+8),(gx+120,KB+OY+34),(24,14,14),-1); [cv2.line(c,(gx+8+i*15,KB+OY+12),(gx+4+i*15,KB+OY+31),(92,72,66),4,cv2.LINE_AA) for i in range(8)]
def carpet(c):
    p=lambda x,y:(int(540+OX+(x-540)*(y-700)/(KT-700)),int(y+OY)); P=[p(330,1352),p(750,1352),p(750,KT),p(330,KT)]
    cv2.fillPoly(c,[np.int32(P)],(38,22,140),cv2.LINE_AA)
    for x in (356,724): L(c,p(x,1352),p(x,KT),(60,170,225),6)
    cv2.polylines(c,[np.int32(P)],True,(18,8,40),5,cv2.LINE_AA); cv2.fillPoly(c,[np.int32([(P[3][0],KT+OY),(P[2][0],KT+OY),(P[2][0],KF+OY+12),(P[3][0],KF+OY+12)])],(28,14,104),cv2.LINE_AA)
def lamp(c):
    x=1120+OX; yb=1470+OY; cv2.ellipse(c,(x,yb),(44,13),0,0,360,(24,14,18),-1,cv2.LINE_AA); L(c,(x,yb),(x,230+OY),(26,16,20),30); L(c,(x,yb),(x,230+OY),(112,84,74),18); L(c,(x-4,yb),(x-4,230+OY),(160,128,112),4)
    cv2.ellipse(c,(x-62,230+OY),(62,58),0,180,360,(26,16,20),30,cv2.LINE_AA); cv2.ellipse(c,(x-62,230+OY),(62,58),0,180,360,(112,84,74),18,cv2.LINE_AA); cv2.ellipse(c,(x-124,262+OY),(62,40),0,180,360,(26,16,20),-1,cv2.LINE_AA); cv2.ellipse(c,(x-124,262+OY),(54,15),0,0,360,(150,225,255),-1,cv2.LINE_AA)
    cv2.rectangle(c,(x-25,1400+OY),(x+25,yb),(26,16,20),-1); cv2.rectangle(c,(x-18,1407+OY),(x+18,yb-5),(112,84,74),-1)
def night(c):
    """the light of the place: dark far walls, warm pools, neon on the wet road"""
    yy,xx=np.mgrid[:VH,:VW].astype(np.float32); X=(xx-OX-540)/760; Y=(yy-OY-1050)/1250; v=np.clip(1.10-.50*(X**2+Y**2),.34,1.05)[...,None]; c*=v*np.float32((1.04,.95,.93))
    for x in (278,540,802): glow(c,0,0,0,0,(70,130,190),.13,26,[(x-26,412),(x+26,412),(x+125,1470),(x-125,1470)]); glow(c,x,1470,150,30,(70,140,205),.30,18)
    glow(c,996,300,70,60,(90,160,215),.45,34); glow(c,1000,1476,140,26,(70,140,205),.35,18)
    for x in (255,825): glow(c,x,225,215,80,(90,30,210),.24,45)
def reflect(c,src,yb,k=.30,bl=(5,15)):
    """what stands on the road is seen in it, upside down"""
    a=src[...,3:]/255; h=VH-(yb+OY); part=src[yb+OY-h:yb+OY][::-1]; aa=part[...,3:]/255; f=np.linspace(k,0,h)[:,None,None]**1.0; prem=cv2.GaussianBlur(part[...,:3]*aa,(0,0),sigmaX=bl[0],sigmaY=bl[1]); ab=cv2.GaussianBlur(aa[...,0],(0,0),sigmaX=bl[0],sigmaY=bl[1])[...,None]
    c[yb+OY:]=c[yb+OY:]*(1-ab*f)+prem*f
def lay(c,sp,M):
    """a sprite by a matrix in world coordinates"""
    M=np.float32(M).copy(); M[:,2]+=(OX,OY); p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,M,(VW,VH),flags=cv2.INTER_AREA); a=np.clip(f[...,3:],0,255)/255; c[:]=c*(1-a)+np.clip(f[...,:3],0,255); return np.dstack([np.where(a>.01,f[...,:3]/np.maximum(a,.01),0).clip(0,255),a*255])
def foot(c,cx,cy,rx,ry,k=.6,bl=7):
    m=np.zeros((VH,VW),np.float32); cv2.ellipse(m,(int(cx+OX),int(cy+OY)),(int(rx),int(ry)),0,0,360,k,-1); m=cv2.GaussianBlur(m,(0,0),bl)[...,None]; c[:]=c*(1-m)+np.float32((22,10,10))*m
def view(c): return cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)
GS,GFY=.73,1462; CSC=.80; WB2=1712; CX0=8-215*CSC; PS=.64
def posts(c,rp=True):
    M=[[PS,0,540*(1-PS)],[0,PS,1490-1474*PS]]
    for x in (118,962): foot(c,540+(x-540)*PS,1488,66,12,.5,6)
    lay(c,rd('d_03_posts.png'),M); rp and lay(c,RO,M)
def man(c,sp,x,s=GS,fy=GFY):
    h,w=sp.shape[:2]; foot(c,x+w*s/2,fy-5,w*s*.36,15); lay(c,sp,[[s,0,x],[0,s,fy-h*s]])
def cartop(c,off=0,p=0,l_=0,roll=0,im=None,pad=0):
    sp=carimg(p,l_,roll) if im is None else im; M=[[CSC,0,CX0+off],[0,CSC,WB2-(1018+pad)*CSC]]
    foot(c,CX0+off+920*CSC,WB2-8,760*CSC,26,.85,12)
    for wx,_ in WC: foot(c,CX0+off+wx*CSC,WB2-3,118*CSC,12,.9,4)
    t=np.zeros_like(c); lay_=lay(t,sp,M); reflect(c,lay_,WB2,.34); 
    glow(c,0,0,0,0,(150,220,255),.16,22,[(CX0+off+300*CSC,WB2-300*CSC),(CX0+off-900,WB2-60),(CX0+off-900,WB2+60),(CX0+off+300*CSC,WB2-262*CSC)])
    lay(c,sp,M)
# the guard at the rope: the whole drawing, mirrored, with the library's stop palm (sheet D, third row)
GM=GL[:,::-1].copy()
def stopguard():
    q=cv2.imread('guard_library_D_basic.png')[628:940,315:627].astype(np.float32); bg=np.median(q[5:60,5:60].reshape(-1,3),0); z=np.zeros(q.shape[:2],np.uint8)
    cv2.fillPoly(z,[np.int32([(34,128),(100,128),(99,164),(99,222),(90,246),(76,254),(56,254),(40,240),(34,205)])],1)
    k=4; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); z=cv2.resize(z,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR); b=cv2.GaussianBlur(q,(0,0),3); q=np.clip(q*1.9-b*.9,0,255)
    near=((np.abs(q-bg).sum(2)<135)&(q[...,0]>q[...,2]-6)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4); out=np.isin(l,[i for i in range(1,n) if st[i,4]>4000]); a=(z>0)&~out; a=cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a=cv2.erode(a,np.ones((5,5)))
    dk=(q.max(2)<75); q[dk]=q[dk]*.35+np.float32((24,18,19))*.65
    return np.dstack([q,cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2)*255]),k
ARM,AK=stopguard()
def gstop(ang=22,sc=2.35,ex=108,ey=428):
    P_=120; h,w=GM.shape[:2]; o=np.zeros((h,w+P_,4),np.float32); b=GM.copy(); yy_,xx_=np.mgrid[:h,:w]
    suit=np.median(b[440:500,240:300,:3].reshape(-1,3),0); z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[np.int32([(0,452),(66,436),(84,420),(112,404),(150,424),(150,512),(0,520)])],1); b[z>0]=0       # the open hand goes
    t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[np.int32([(150,396),(152,372),(206,360),(207,500),(152,500)])],1); b[t>0,:3]=suit                                             # and its sleeve across the jacket
    cv2.line(b,(150,404),(151,518),(14,10,16,255),6,cv2.LINE_AA); o[:,P_:]=b
    M=cv2.getRotationMatrix2D((66*AK,246*AK),ang,sc/AK); M[:,2]+=[P_+ex-66*AK,ey-246*AK]; p_=ARM.copy(); p_[...,:3]*=p_[...,3:]/255; f=cv2.warpAffine(p_,M,(w+P_,h),flags=cv2.INTER_AREA); a=np.clip(f[...,3:],0,255)/255
    rim=cv2.dilate(a[...,0],np.ones((3,3)))[...,None]; o[...,:3]=o[...,:3]*(1-rim)+np.float32((14,10,16))*rim; o[...,3]=np.maximum(o[...,3],rim[...,0]*255); o[...,:3]=o[...,:3]*(1-a)+np.clip(f[...,:3],0,255); return o,P_
GST,GP=gstop()
def front(dy=0):
    """from the door toward the road: pavement under everyone's feet, the kerb behind them, then the road"""
    im=street(440); kt,kb=1372,1406; vx,vy=440,880; ink=(40,26,26)
    im[kt-34:kt]=im[kt-34:kt]*np.linspace(.9,.45,34)[:,None,None]                         # the gutter's dark line on the far side
    im[kt:kb]=(150,126,120); im[kb:]=np.float32((96,73,68))*np.linspace(.82,1.16,H-kb)[:,None,None]
    for x in range(-60,1200,250): L(im,(x,kt),(x+6,kb),ink,4)
    for x in range(-2600,3800,330): t=(kb-vy)/(H-vy); L(im,(vx+(x-vx)*t,kb),(x,H),ink,4)
    for y in (1478,1590,1752): L(im,(0,y),(W,y),ink,4)
    for y in (kt,kb): L(im,(0,y),(W,y),ink,6)
    p=lambda x,y:(int(vx+(x-vx)*(y-vy)/(H-vy)),y); P=[p(-60,kt),p(770,kt),p(770,H),p(-60,H)]; cv2.fillPoly(im,[np.int32(P)],(38,22,140),cv2.LINE_AA)
    for x in (-8,718): L(im,p(x,kt),p(x,H),(60,170,225),9)
    L(im,P[0],P[3],(18,8,40),6); L(im,P[1],P[2],(18,8,40),6); L(im,P[0],P[1],(18,8,40),6)
    m=np.zeros((H,W),np.float32); cv2.ellipse(m,(600,1900),(640,330),0,0,360,1,-1); im+=cv2.GaussianBlur(m,(0,0),70)[...,None]*np.float32((40,80,118))*.42   # the light of the club's door, behind us
    yy,xx=np.mgrid[:H,:W].astype(np.float32); im*=np.clip(1.06-.34*(((xx-560)/760)**2+((yy-1150)/1150)**2),.45,1.05)[...,None]; return im
def ft(im,cx,cy,rx,ry,k=.55,bl=8):
    m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,k,-1); m=cv2.GaussianBlur(m,(0,0),bl)[...,None]; im[:]=im*(1-m)+np.float32((18,8,8))*m
if __name__=='__main__':
    c=wall(); ground(c); carpet(c); lamp(c); night(c); posts(c); man(c,GL,-82); cartop(c)
    cv2.imwrite('p_1a.png',view(c).clip(0,255).astype(np.uint8))
    c=wall(); ground(c); carpet(c); lamp(c); night(c); posts(c); man(c,GL,-82); cv2.imwrite('p_empty.png',view(c).clip(0,255).astype(np.uint8))
    im=front(); sh_=GM.shape; print('GM',sh_)
    ft(im,350,1768,210,20); put(im,STAND,350-255*1.12,612,1.12); P=1.08; X=(W-W*P)/2-6; y=118+90
    for x in (150,): ft(im,X+118*P,1712+90,110,15)
    put(im,PO,X,y,P); put(im,RO[:,::-1],X,y,P); gs=1.49; fy=1822; gx=585; ft(im,gx+sh_[1]*gs*.62,fy-6,215,24)
    cv2.imwrite('gm.png',GST); put(im,GST,gx-GP*gs,fy-sh_[0]*gs,gs); cv2.imwrite('p_1c.png',im.clip(0,255).astype(np.uint8))
    o=street(700)
    import os
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%n,s)
    w,h=540,960; B=Image.new('RGB',(3*w+4*20,h+80),(22,20,26)); d=ImageDraw.Draw(B)
    for i,(f,t) in enumerate((('p_1a.png','1a  UŽRAKINTA'),('p_1c_v1.png','1c  BUVO'),('p_1c.png','1c  DABAR'))):
        B.paste(Image.open(f).resize((w,h),Image.LANCZOS),(20+i*(w+20),20)); d.text((20+i*(w+20),h+28),t,font=F('Bold',30),fill=(240,190,60) if 'DABAR' in t else (150,150,160))
    B.save('/home/claude/out/E10_gatve.png')
