"""E10: Dad's hand with the cup at table level, and a guard who really holds the board"""
from place import *
import place
S_=2                                                            # cup and page are drawn by vector
# ---- Dad's hand: the big drawing of Follow the Money (cu_father_glass_hand_open), without its glass
def dadhand():
    q=cv2.imread('hh/c.jpg')[820:2420,120:1000].astype(np.float32); h,w=1600,880; o=np.zeros((3000,w+200,4),np.float32); m=np.zeros((h,w),np.uint8)
    P=[(345,40),(520,38),(600,65),(690,112),(745,145),(780,185),(797,240),(780,295),(738,338),(760,375),(768,425),(750,475),(715,510),(680,525),(655,530),(655,590),(620,630),(560,648),(470,642),(400,672),(372,715),(385,745),(405,760),(450,768),(620,768),(632,830),(650,915),(612,950),(640,1040),(655,1100),(95,1100),(60,1040),(45,930),(26,790),(40,740),(80,705),(40,600),(10,430),(5,310),(50,180),(110,100),(180,65)]
    cv2.fillPoly(m,[np.int32(P)],1); k=m.copy(); k[:,:]=m; ink=(2,2,38)
    wh=(q.min(2)>150)&(q[...,2]-q[...,0]<45)&(m>0)&(np.mgrid[:h,:w][1]>440)&(np.mgrid[:h,:w][0]>560); q[cv2.dilate(wh.astype(np.uint8),np.ones((9,9)))>0]=ink                                    # what is left of the glass's foot
    sk=np.median(q[600:700,160:330].reshape(-1,3),0); wr=np.int32([(330,600),(455,628),(560,640),(632,606),(652,640),(640,700),(604,752),(560,790),(330,800)])   # the heel of his hand, where the glass stood
    cv2.fillPoly(q,[wr],tuple(sk.tolist()),cv2.LINE_AA); cv2.fillPoly(m,[wr],1)
    cv2.polylines(q,[np.int32([(470,626),(560,638),(618,622),(640,596)])],False,ink,34,cv2.LINE_AA); cv2.polylines(q,[np.int32([(640,596),(650,650),(632,712),(596,770)])],False,ink,34,cv2.LINE_AA); cv2.polylines(q,[np.int32([(160,790),(250,806),(360,800),(480,776),(620,752)])],False,ink,34,cv2.LINE_AA)
    cv2.polylines(m,[np.int32([(640,596),(650,650),(632,712),(596,770)])],False,1,34)
    suit=np.median(q[1060:1090,200:500].reshape(-1,3),0)
    sl=np.int32([(112,1040),(640,1040),(820,3000),(270,3000)]); z=np.zeros((3000,w+200,4),np.float32); cv2.fillPoly(z,[sl],(*suit.tolist(),255)); 
    for a,b in ((sl[0],sl[3]),(sl[1],sl[2])): cv2.line(z,tuple(a.tolist()),tuple(b.tolist()),(*ink,255),36,cv2.LINE_AA)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]; o=z; o[:h,:w,:3]=o[:h,:w,:3]*(1-a)+q*a; o[:h,:w,3]=np.maximum(o[:h,:w,3],a[...,0]*255)
    cv2.line(o,(612,950),(652,1100),(*ink,255),36,cv2.LINE_AA); return o
DH=dadhand()
def cupimg(w=360):
    import cairo
    W_,H_=w+80,int(w*.95)+80; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W_,H_); c=cairo.Context(sf); c.translate(40,40); ink=(.15,.01,.01); r=w/2; ry=w*.13; hh=w*.80
    def body(): c.new_path(); c.move_to(0,ry); c.curve_to(w*.01,hh*.55,w*.10,hh*.93,w*.27,hh*.985); c.curve_to(w*.42,hh*1.03,w*.58,hh*1.03,w*.73,hh*.985); c.curve_to(w*.90,hh*.93,w*.99,hh*.55,w,ry); c.close_path()
    body(); c.set_source_rgb(.965,.955,.95); c.fill_preserve(); c.save(); c.clip(); c.new_path(); c.move_to(w*.80,0); c.curve_to(w*.86,hh*.5,w*.72,hh*.85,w*.45,hh*1.1); c.line_to(w*1.1,hh*1.1); c.line_to(w*1.1,0); c.close_path(); c.set_source_rgb(.84,.82,.84); c.fill(); c.restore()
    body(); c.set_source_rgb(*ink); c.set_line_width(w*.045); c.set_line_join(1); c.stroke()
    for rx,yy_,col in ((r,ry,(.985,.98,.975)),(r*.88,ry*1.06,(.26,.12,.07))):
        c.save(); c.translate(r,yy_); c.scale(rx,ry*rx/r); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(w*.045 if rx==r else w*.018); c.stroke()
    c.save(); c.translate(r*.8,ry*1.1); c.scale(r*.42,ry*.30); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.62,.38,.22,.8); c.fill()
    sf.flush(); p=np.ndarray((H_,W_,4),np.uint8,sf.get_data()).astype(np.float32).copy(); p[...,:3]*=255/np.maximum(p[...,3:],1); return p
CUPV=cupimg()
def page():
    import cairo
    w,h=900,1240; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(sf); c.rectangle(6,6,w-12,h-12); c.set_source_rgb(.985,.965,.90); c.fill_preserve(); c.set_source_rgb(.10,.05,.07); c.set_line_width(12); c.stroke()
    c.select_font_face('Inter',0,1); c.set_font_size(90); t='CLUB MANAGER'; ex=c.text_extents(t); c.move_to(w/2+38-ex.width/2-ex.x_bearing,715); c.show_text(t)
    c.set_source_rgb(.72,.66,.60); c.set_line_width(20); c.set_line_cap(1)
    for i_,l_ in enumerate((780,620,780,500)): c.move_to(110,820+88*i_); c.line_to(l_,820+88*i_); c.stroke()
    sf.flush(); p=np.ndarray((h,w,4),np.uint8,sf.get_data()).astype(np.float32).copy()
    f=cv2.imread('sofl.png')[10:248,122:382].astype(np.float32); k=540/238; f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); cream=(f[...,2]>225)&(f[...,1]>205)&(f[...,0]>170)&(f[...,0]<222); cream[:int(f.shape[0]*.60)]=False; f[cream]=(52,46,48); bg=(np.abs(f-np.array([222,208,205])).sum(2)<50); f[bg]=(176,196,120)
    X,Y=(w-f.shape[1])//2,60; p[Y:Y+f.shape[0],X:X+f.shape[1],:3]=f; cv2.rectangle(p,(X,Y),(X+f.shape[1],Y+f.shape[0]),(18,10,26,255),9,cv2.LINE_AA); return p
PG=page()
QD=np.float32([(322,640),(935,640),(1040,1640),(180,1640)])           # the page on the table, seen from Dad's place
def table6():
    im=np.zeros((H,W,3),np.float32); t=cv2.GaussianBlur(cv2.resize(cv2.imread('ck_front.jpg').astype(np.float32)[250:1100],(W,620)),(0,0),16)*.42; im[:620]=t
    yy=np.linspace(0,1,H)[:,None,None]; felt=np.float32((60,104,34))*(.72+.42*yy); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(540,2050),(1250,1610),0,0,360,1,-1,cv2.LINE_AA); rim=np.zeros((H,W),np.float32); cv2.ellipse(rim,(540,2050),(1330,1690),0,0,360,1,-1,cv2.LINE_AA)
    im=im*(1-rim[...,None])+np.float32((28,42,92))*rim[...,None]; cv2.ellipse(im,(540,2050),(1330,1690),0,180,360,(16,12,28),9,cv2.LINE_AA); im=im*(1-m[...,None])+felt*m[...,None]; cv2.ellipse(im,(540,2050),(1250,1610),0,180,360,(16,12,28),9,cv2.LINE_AA); cv2.ellipse(im,(540,2050),(1190,1545),0,180,360,(92,150,86),5,cv2.LINE_AA)
    g_=np.zeros((H,W),np.float32); cv2.ellipse(g_,(600,1050),(560,620),0,0,360,1,-1); im+=cv2.GaussianBlur(g_,(0,0),110)[...,None]*np.float32((30,52,58))*.55
    def quad(q,sp,al=1.):
        h,w=sp.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q); p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpPerspective(p,M,(W,H),flags=cv2.INTER_AREA); a=f[...,3:]/255*al; im[:]=im*(1-a)+f[...,:3]*al
    sh=np.zeros_like(PG); sh[...,3]=255; sh=cv2.copyMakeBorder(sh[40:-40,40:-40],40,40,40,40,cv2.BORDER_CONSTANT,value=(0,0,0,0)); sh=cv2.GaussianBlur(sh,(0,0),16); quad(QD+np.float32((10,22)),sh,.55); quad(QD,PG); return im
T6=table6()
HS=.60; CPX,CPY=668,905                                           # where the cup's foot comes down: on her face
def shot6(t,at=.22,dur=.42):
    im=T6.copy(); u=e(at,at+dur,t); a=1-so(min(u*1.2,1)); b=(1-u**2.4) if u<1 else 0; dx,dy=-880*a,-175*b+110*a
    land=at+dur
    if t>=land: dy=-9*np.exp(-15*(t-land))*abs(np.cos(30*(t-land)))
    gap=max(-dy,0); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(CPX+12+dx+gap*.35),CPY-16),(int(128+gap*.12),int(36+gap*.05)),0,0,360,1,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),7+gap*.07)[...,None]*.55*(1-min(gap/420,.7)); im=im*(1-m)+np.float32((26,18,16))*m
    cs=.80; cx,cy=CPX+dx,CPY+dy; L0=cx-180*cs
    a_=28; hx,hy=L0+34,cy-145                                          # his fingers close over the handle
    M=cv2.getRotationMatrix2D((760,330),-a_,HS); M[:,2]+=[hx-760,hy-330]
    # the arm's shadow on the page
    p=DH.copy(); sm_=cv2.warpAffine(p[...,3],np.float32(M)+np.float32([[0,0,26],[0,0,34]]),(W,H))/255; sm_=cv2.GaussianBlur(sm_,(0,0),14)[...,None]*.34; im=im*(1-sm_)+np.float32((26,18,16))*sm_
    warp(im,CUPV,[[cs,0,cx-(CUPV.shape[1]/2)*cs],[0,cs,cy-(CUPV.shape[0]-46)*cs]]); warp(im,DH,M); return im
# ---- the guard who holds the board's edge (sheet D, the hand on the door handle)
def grip():
    q=cv2.imread('guard_library_D_basic.png')[941:1254,628:941].astype(np.float32); bg=np.median(q[5:60,5:60].reshape(-1,3),0); z=np.zeros(q.shape[:2],np.uint8)
    cv2.fillPoly(z,[np.int32([(206,200),(232,198),(246,192),(250,187),(258,186),(262,190),(268,191),(284,190),(291,196),(292,222),(288,234),(264,234),(258,232),(250,229),(244,232),(214,240),(206,236)])],1)
    k=4; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); z=cv2.resize(z,None,fx=k,fy=k); b=cv2.GaussianBlur(q,(0,0),3); q=np.clip(q*1.9-b*.9,0,255); near=((np.abs(q-bg).sum(2)<135)&(q[...,0]>q[...,2]-6)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4); out=np.isin(l,[i for i in range(1,n) if st[i,4]>4000]); a=((z>0)&~out).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a=cv2.erode(a,np.ones((3,3)))
    dk=q.max(2)<75; q[dk]=q[dk]*.35+np.float32((24,18,19))*.65; s=np.dstack([q,cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2)*255])[:,::-1].copy()
    sc=2.35; pad=150; h,w=GM.shape[:2]; mx=313-156                                          # mirrored: the head's middle
    M=np.float32([[sc/k,0,pad+215-mx*sc+112],[0,sc/k,116-124*sc+44]]); p=s.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,M,(w+pad,h),flags=cv2.INTER_AREA); al=f[...,3:]/255; arm=np.zeros((h,w+pad,4),np.float32); rim=cv2.dilate(al[...,0],np.ones((3,3)))[...,None]; arm[...,:3]=np.float32((14,10,16))*(1-al)+np.clip(f[...,:3],0,255); arm[...,3]=rim[...,0]*255
    b=GST.copy(); cl=GM.copy(); z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[np.int32([(0,452),(66,436),(84,420),(112,404),(150,424),(150,512),(0,520)])],1); cl[z>0]=0; suit=np.median(GM[440:500,240:300,:3].reshape(-1,3),0); t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[np.int32([(150,396),(152,372),(206,360),(207,500),(152,500)])],1); cl[t>0,:3]=suit; cv2.line(cl,(150,404),(151,518),(14,10,16,255),6,cv2.LINE_AA)
    body=np.zeros((h,w+pad,4),np.float32); body[:,pad:]=cl; return body,arm,pad,(pad+215-(275-156)*sc+112,116+(210-124)*sc+44)
GBODY,GARM,GPAD,GH=grip(); print('hand',GH)
if __name__=='__main__':
    a=[shot6(t) for t in (.1,.36,.5,1.2)]; gg=np.zeros((H,W,3),np.float32)+130; put(gg,GBODY,60,300,1.5); put(gg,GARM,60,300,1.5); a.append(gg)
    cv2.imwrite('v1.png',np.hstack([cv2.resize(i.clip(0,255).astype(np.uint8),(432,768),interpolation=cv2.INTER_AREA) for i in a]))
