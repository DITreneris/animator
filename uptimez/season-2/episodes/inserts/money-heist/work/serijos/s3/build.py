"""One Sip (3 serija): eskizai   python3 build.py [nr ...]   -> st/NN.png, kadrai.png"""
import sys,os; W_=sys.argv[1:]; sys.path.insert(0,"/home/claude/ag/heist/namas/H"); sys.argv=["x"]
from going_up import *
import going_up as GU_; _cab=GU_.cabin; GU_.cabin=lambda im,y,*a,**q: im if y<0 else _cab(im,y,*a,**q)    # a cabin above the picture is simply not drawn
sys.path.insert(0,'/home/claude/ag/heist/serijos'); from bendra import light; bag=light(bag)
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; SET=cv2.imread(H_+"dekor/Aukstas_5.png").astype(np.float32)
# ---- the set: empty floor, and its desk as a loose piece
RT,RB,RLEFT,RS_=250,777,302,.92; CS=1.15; TOP,FEET=612,736; CABX=790       # the room in view 2; table tops, feet; the counter's left end
@once
def floor5():
    """only windows and floor: the painting's first window taken again and again, its own frame between"""
    a=SET.copy(); a[408:456,112:500]=a[406:407,112:500]; a[456:478,112:512]=SET[456:478,506:507]; a[478:654,112:512]=SET[478:654,508:509]; p=a[:,116:484]
    m=a[:,561:586].copy(); m[285:456]=m[284:285]; m[456:]=p[456:,:25]; return np.hstack([p,m,p,m,p])
def piece(x0,y0,x1,y1,P): h=SET[y0:y1,x0:x1].copy(); m=np.zeros(h.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(x-x0,y-y0) for x,y in P])],1,cv2.LINE_AA); return prem(h,cv2.GaussianBlur(m.astype(np.float32),(0,0),.6))
@once
def counter():
    """the painted counter with the coffee machine, turned round: the machine is at its right end"""
    a=piece(506,288,926,500,[(530,379),(905,379),(923,397),(923,407),(918,409),(918,499),(516,499),(516,409),(510,406),(510,397)]); b=piece(506,288,926,500,[(533,296),(538,292),(604,292),(606,300),(606,330),(612,345),(612,365),(604,388),(533,388)]); return (a*(1-b[...,3:])+b)[:,::-1].copy()
@once
def deskp():
    """half the painted desk and its mirror: a whole one, its front closed down to the floor (Pam has no legs on her sheet)"""
    h=SET[410:612,240:497].copy(); h[128:192,0:186]=h[118:119,0:186]; h[192:197,0:186]=(18,22,40); m=np.zeros((202,257),np.uint8); cv2.fillPoly(m,[np.int32([(0,0),(199,0),(256,41),(256,64),(242,66),(242,200),(0,200)])],1,cv2.LINE_AA); p=prem(h,cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)); return cv2.resize(np.hstack([p[:,::-1],p]),(480,202),interpolation=cv2.INTER_AREA)
@once
def pamn(n):
    """Pam of the new sheet; 3 is turned round (reaches left); 5 has no rope, her fists take the desk"""
    a=cv2.imread(H_+"poz/pam_%02d.png"%n,-1).astype(np.float32); b=a[...,:3]; al=a[...,3]/255
    if n==5:
        tan=lambda q:(q[...,2]-q[...,0]>45)&(q[...,2]<225)
        al[140:172,:34]=0; z=np.zeros(al.shape,np.uint8); z[150:172,72:104]=1; al[(z>0)&(tan(b)|(b.max(2)<70))]=0
        t=np.zeros(al.shape,np.uint8); cv2.fillPoly(t,[np.int32([(124,178),(142,178),(152,239),(130,239)])],1); b=cv2.inpaint(b.astype(np.uint8),t,5,cv2.INPAINT_TELEA).astype(np.float32)
    p=prem(b,al); return p[:,::-1].copy() if n==3 else p
MID={2:93,3:147,5:170,7:96,10:110,13:80}
@once
def valecup():
    a=cv2.imread(PK+"vale_puodelis.png"); a[:75,:75]=a[90:91,5:6]; p=flat_cut(a,800,20); al=p[...,3].copy(); q=(al[330:500,240:380]<.5).astype(np.uint8); n,l=cv2.connectedComponents(q,connectivity=4); e=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]])
    al[330:500,240:380][(l>0)&~np.isin(l,e)]=1; return prem(a,al)                                # his cup has the colour of the sheet: fill it again
def mug(im,x,y,w):
    """her yellow mug, its foot on x,y"""
    def f(c):
        c.translate(x,y); c.scale(w/100.,w/100.)
        for lw,col in ((34,INK),(18,(.87,.67,.26))): c.new_path(); c.arc(62,-58,26,0,7); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
        c.move_to(-50,-112); c.line_to(-46,-6); c.curve_to(-30,4,30,4,46,-6); c.line_to(50,-112); c.close_path(); fill(c,(.87,.67,.26),9); c.save(); c.translate(0,-112); c.scale(1,.26); c.arc(0,0,50,0,7); c.restore(); fill(c,(.29,.16,.10),8)
        for d in (-16,16): c.move_to(d,-138); c.curve_to(d+16,-156,d-16,-172,d,-192); c.set_source_rgb(.95,.95,.97); c.set_line_width(8); c.stroke()
    return paint(im,f)
def knot(c,x,y,w): [rope(c,[(x-w*1.5,y+d),(x+w*1.5,y+d+2)],w) for d in (-w,0,w)]; rope(c,[(x-w*.8,y-w*1.4),(x+w*.8,y+w*1.4)],w)
def say(im,t,x,y,w,tx,ty,h=100,size=56):
    """a bubble; its tail leaves the side nearest to tx,ty"""
    def f(c):
        c.new_path(); r=26; [c.arc(*a) for a in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path(); fill(c,(1,.99,.95),7)
        if x<=tx<=x+w: m=min(max(tx,x+50),x+w-50); e=y+h-4 if ty>y else y+4; P=[(m-20,e),(tx,ty),(m+20,e)]; q=(m-17,e-5,34,10)
        else: e=x+4 if tx<x else x+w-4; P=[(e,y+h*.3),(tx,ty),(e,y+h*.7)]; q=(e-9 if tx<x else e-5,y+h*.3+4,14,h*.4-8)
        c.move_to(*P[0]); c.line_to(*P[1]); c.line_to(*P[2]); c.set_source_rgb(1,.99,.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.rectangle(*q); c.set_source_rgb(1,.99,.95); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    return paint(im,f)
def fili(im,sheet,n,k,x,y,loose=False):
    """Filipe; his upper fist is on the rope at x,y"""
    p=cell(sheet,n).copy(); al=p[...,3]>.5
    if sheet=="virve_sonas": col=np.where(al[3])[0]; rx=int(np.median(col)); ry={3:62,4:118,6:88,9:170,11:85,12:115}[n]
    else: rx,ry={1:(307,138)}[n]; p[:95]=0
    if sheet=="virve_sonas": p[:ry-34]=0
    return stick(im,p,k,rx,ry,x,y)
def VB(): x0,y0,x1,y1=box(vale()); return (x0+x1)/2,y1-6
DW=.60; DX=288                                                  # the desk's scale and width
def inside(im,x0,n,px,k=1.3,cup=None,knot_=True,behind=False,low=0):
    """furniture and Pam in the open floor. x0: the desk's left edge; behind: she stands behind the desk, else behind the counter"""
    p=pamn(n); bot=(TOP+(237-156)*k) if n==5 else TOP+62; fig=lambda q:stick(q,p,k,MID[n],len(p)-1,px,bot+low); dsk=lambda q:stick(q,deskp(),DW,0,200,x0,FEET)
    if behind: im=dsk(fig(im)); im=stick(im,counter(),CS,0,211,CABX,FEET)
    else: im=stick(fig(dsk(im)),counter(),CS,0,211,CABX,FEET)
    return mug(im,x0+cup,TOP+13,58) if cup else im
# ---- view 1: the whole house (the camera of Going Up)
def dark(im,i,j): s=win(im,i,j,1); g=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(g*.6+im[s]*.4)*.10
def pasas(x0,n,px,man,fy,cup=None,drink=False):
    """x0, px: as in the near view; fy: the height of his fist"""
    s_=354/778.; im=PL_lift(house2(-400,None,{(0,0),(1,0),(1,2)},[],9)); r=np.zeros((OH,OW,3),np.float32); a=floor5(); h=int(round((RB-RT)/RS_)); r[RT*Z:RB*Z,RLEFT*Z:]=cv2.resize(a[654-h:654,:int(778/RS_)],(778*Z,(RB-RT)*Z),interpolation=cv2.INTER_AREA)
    r=inside(r,x0,n,px,1.06,cup); r=paint(r,lambda c:(rope(c,[(x0+12,TOP+24),(302,748)],16),knot(c,x0+14,TOP+24,14))); y0=int(RB-185/s_); r=cv2.resize(r[y0*Z:RB*Z,RLEFT*Z:],(354*Z,185*Z),interpolation=cv2.INTER_AREA); q=im.copy(); q[195*Z:380*Z,228*Z:582*Z]=r
    for i in (0,1): im[win(im,i,0)]=q[win(im,i,0)]
    im=paint(im,lambda c:(rope(c,[(207,b_(0)-15),(176,b_(0)-14),(RX,b_(0)+2),(RX,fy+250)],8),c.rectangle(CX[1]-12,RY[0],10,WH),fill(c,K.DARK)))
    im=stick(im,bag(),.125,600,120,RX,fy+232); im=fili(im,"virve_sonas",man,.50,RX,fy); o=im.copy()
    im=stick(im,valecup(),.34,300,480,CX[1]+92,b_(2)-6) if drink else stick(im,vale(),.34,*VB(),CX[1]+92,b_(2)-14)
    im=front(im,1,2,rm(1,2,VDESK)); o[win(im,1,2)]=im[win(im,1,2)]; return o
def PL_lift(im):
    """the empty cabin stays on top, its light off"""
    im=cabin(im,RY[0],None); q=slice((RY[0]-4)*Z,(b_(0)+4)*Z),slice((LX+4)*Z,(LX+LW-4)*Z); im[q]=im[q]*.28+np.float32((40,24,16)); return im
# ---- view 2: the same left side, near; the top floor cut open
Q=2.85; X1=lambda x:(x-208)*Q+285; Y1=lambda y:(y-195)*Q+250
@once
def shell():
    im=PL.copy()
    for i in range(3):
        for j in range(1,5): (i==2 and j==4) or dark(im,i,j)
    M=np.float32([[Q,0,(285-208*Q)*Z],[0,Q,(250-195*Q)*Z]]); im=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255); s=.92; h=int(round((RB-RT)/s)); a=floor5()[654-h:654,:int((1080-RLEFT)/s)]
    im[RT*Z:RB*Z,RLEFT*Z:]=cv2.resize(a,((1080-RLEFT)*Z,(RB-RT)*Z),interpolation=cv2.INTER_CUBIC)
    def edge(c):
        c.rectangle(-20+RLEFT,RT-16,1200,18); fill(c,(.30,.37,.50),6); c.rectangle(RLEFT-20,RB,1200,26); fill(c,(.50,.58,.72),6)
        c.rectangle(RLEFT-20,RT-4,24,86); fill(c,WALL_,6); c.rectangle(RLEFT-20,724,24,60); fill(c,WALL_,6); c.rectangle(172,724,138,26); fill(c,(.50,.58,.72),6)
    return paint(im,edge)
HX=188
def arti(x0,n,px,cup=None,man=None,fy=None,behind=False,cut=False,sheet="virve_sonas",skid=0,low=0):
    """x0: the desk's left edge; he hangs lower as the desk is nearer to the window"""
    fy=fy or 810+(501-x0)*1.15; im=inside(shell().copy(),x0,n,px,1.3,cup,behind=behind,low=low)
    if skid: im=paint(im,lambda c:[(c.move_to(x0+DX+14,y),c.line_to(x0+DX+14+l*skid,y),c.set_source_rgb(.98,.90,.72),c.set_line_width(6),c.stroke()) for y,l in ((655,80),(690,120),(722,70))])
    kx,ky=x0+14,TOP+28; im=paint(im,lambda c:(rope(c,[(kx,ky),(250,718),(206,720),(HX,738),(HX,fy+300 if not cut else 790)],14),knot(c,kx,ky,13)))
    if cut: im=paint(im,lambda c:rope(c,[(HX,fy+215),(HX,fy+300)],14))
    im=stick(im,bag(),.155,600,110,HX,fy+274); return fili(im,sheet,man,.70,HX,fy)
# ---- the one cut-in: his eyes, up the rope
def jo_akimis():
    im=K.up_wall(np.zeros((1920,1080,3),np.float32)); im=draw(im,lambda c:(c.rectangle(170,215,740,560),fill(c,(.98,.74,.36),22))); k,PX=2.12,520; p=pamn(12); X=PX+(97-92)*k
    w=draw(im,lambda c:rope(c,[(PX+(216-92)*k,775-(238-196)*k),(940,700)],20)); im[226:764,181:899]=w[226:764,181:899]; im=K.at(im,p,k,92,238,PX,775)
    im=draw(im,lambda c:(c.rectangle(130,770,820,48),fill(c,(.44,.52,.66),12)))
    im=draw(im,lambda c:(c.move_to(X-13,764),c.line_to(X+13,764),c.line_to(X+70,2000),c.line_to(X-60,2000),c.close_path(),fill(c,(.83,.64,.34),12),[(c.move_to(X-15-43*t,770+1230*t),c.line_to(X+15+52*t,760+1190*t),c.set_source_rgb(.50,.33,.14),c.set_line_width(4+7*t),c.stroke()) for t in np.linspace(.01,1,24)**1.35]))
    im=K.at(im,hand(8),2.1,150,140,X+12,1130,30); im=K.at(im,hand(7),2.0,230,140,X+10,1480,-14); return cv2.resize(im,(OW,OH),interpolation=cv2.INTER_CUBIC)
FR=[("01","0-1.5 One sip.",lambda:say(arti(430,3,905,165,11,skid=.45),"One sip.",690,205,245,890,352,92)),
 ("02","1.5-4 Perfetto.",lambda:say(pasas(430,3,915,3,470,165),"Perfetto.",250,452,270,150,500,92,52)),
 ("03","4-6 stalas i kaire = jis zemyn",lambda:arti(306,3,925,165,4,skid=1)),
 ("04","6-8 ji traukia = jis aukstyn",lambda:say(arti(501,5,944,140,6),"Basta!",400,900,250,215,880)),
 ("05","8-11 ji pavargo, Vale geria",lambda:pasas(306,7,915,12,640,165,True)),
 ("06","11-13.5 ji traukia stipriau",lambda:pasas(501,5,912,9,420,130)),
 ("07","13.5-16.5 ji randa virve",lambda:arti(306,10,455,256,11,behind=True)),
 ("08","16.5-20 Basta! - Okay.",lambda:say(say(jo_akimis(),"Okay.",690,250,200,600,440),"Basta!",90,1180,270,170,1400)),
 ("09B","20-23 kabo ore -> 4 serija",lambda:arti(306,13,410,256,1,fy=1010,behind=True,cut=True,sheet="krenta"))]
if __name__=="__main__":
    for n,t,f in FR:
        if not W_ or n in W_: cv2.imwrite(HERE+"st/%s.png"%n,cv2.resize(f().clip(0,255).astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
    T=[]
    for n,t,f in FR: q=cv2.copyMakeBorder(cv2.resize(cv2.imread(HERE+"st/%s.png"%n),(432,768),interpolation=cv2.INTER_AREA),46,10,8,8,cv2.BORDER_CONSTANT,value=(28,24,30)); cv2.putText(q,n+"  "+t,(10,31),0,.62,(235,235,235),1,cv2.LINE_AA); T.append(q)
    T.append(np.full_like(T[0],(28,24,30)))
    cv2.imwrite(HERE+"kadrai.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
