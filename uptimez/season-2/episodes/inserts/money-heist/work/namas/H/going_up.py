"""Going Up on the painted empty house: a window lights up only when its gag begins.   python3 going_up.py"""
import sys; sys.path.insert(0,"/home/claude/ag/heist/namas/E")
from namas5x5_v3 import *
H_="/home/claude/ag/heist/namas/H/"; LM=LX-14
P0=cv2.resize(cv2.imread(H_+"dekor/Namas_tuscias.png"),(OW,OH),interpolation=cv2.INTER_CUBIC).astype(np.float32)
CAB=P0[(RY[4]-6)*Z:(b_(4)+10)*Z,(LX-1)*Z:(LX+LW+2)*Z].copy()
def plate():
    p=P0.copy(); y0,y1=(RY[4]-10)*Z,(b_(4)+8)*Z; p[y0:y1,(LX+4)*Z:(LX+LW-4)*Z]=p[y0-220*Z:y1-220*Z,(LX+4)*Z:(LX+LW-4)*Z]; d=slice((LM-13)*Z,(LM+13)*Z); q=slice((RY[4]+80)*Z,(RY[4]+106)*Z)
    p[q,d]=p[(RY[3]+80)*Z:(RY[3]+106)*Z,d]; w=slice(834*Z,886*Z); p[70*Z:97*Z,w]=p[70*Z:97*Z,800*Z:826*Z].mean(1,keepdims=True); p[52*Z:63*Z,w]=p[52*Z:63*Z,800*Z:826*Z].mean(1,keepdims=True); p[63*Z:70*Z,w]=p[63*Z:70*Z,800*Z:826*Z].mean(1,keepdims=True); return p
PL=plate()
def win(im,i,j,d=5): return slice((RY[j]+d)*Z,(b_(j)-d)*Z),slice((CX[i]+d)*Z,(CX[i]+WW-d)*Z)
def front(im,i,j,poly,pl=None):
    """furniture of the painting in front of the person"""
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([[v*Z for v in p] for p in poly])],1,cv2.LINE_AA); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; return im*(1-a)+PL*a
def rm(i,j,poly): return [at(i,j,*p) for p in poly]
ch=lambda x,y:(446+(x-596)*.532,901+(y-345)*.518)
def who(name,im,i,j,pose=1):
    """the person of one window, clipped to its glass"""
    o=im.copy()
    if name=="robot": im=stick(im,robot(),.094,625,2100,CX[2]+74,b_(0)+6); im=front(im,2,0,rm(2,0,TABLE)); im=stick(im,bag(),.085,600,690,CX[2]+120,b_(0)-26) if pose else im
    if name=="cain": im=stick(im,cain_right(),.42,330,492,CX[2]+118,b_(1)+2)
    if name=="vale": im=stick(im,vale_wave(),.34,256,395,CX[1]+92,b_(2)-14); im=front(im,1,2,rm(1,2,VDESK)); im=paint(im,lambda c:(c.move_to(CX[1]+164,b_(2)-18),c.line_to(CX[1]+162,b_(2)-52),c.line_to(CX[1]+142,b_(2)-66),c.set_source_rgb(*INK),c.set_line_width(6),c.stroke(),c.save(),c.translate(CX[1]+138,b_(2)-70),c.rotate(-.85),c.rectangle(-9,-18,18,32),fill(c,(.16,.16,.20),3),c.restore()))
    if name=="must": x,y=ch(748,492); im=stick(im,rgba(H_+"poz/tyrejas_%02d.png"%pose),.80,58,142,x,y); im=front(im,1,3,[ch(*p) for p in ((594,452),(700,452),(728,470),(737,500),(737,612),(600,612))])
    if name=="otto": im=stick(im,rgba(PK+"otto_mirkteli.png" if pose==2 else PK+"otto_graztas.png"),.19,500,990,CX[0]+62,b_(4)+2)
    if name=="tv":
        tv=cv2.resize(K.street(1.75,640,1180)[760:1580,0:1054],(540,420),interpolation=cv2.INTER_AREA).astype(np.float32); k=.40; w=cv2.warpAffine(ruby(16),np.float32([[k,0,270-463*k],[0,k,190-391*k]]),(540,420),flags=cv2.INTER_AREA); tv=tv*(1-w[...,3:])+w[...,:3]
        tv=over(tv,cv(lambda c:(c.rectangle(14,14,150,62),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(50),c.move_to(32,62),c.set_source_rgb(1,1,1),c.show_text("LIVE")),540,420,1)); im=screen(im,tv)
    o[win(im,i,j)]=im[win(im,i,j)]; return o
def cabin(im,y,rider=None,h=160,flip=False):
    Y=int(round((y-6)*Z)); X=(LX-1)*Z; im[Y:Y+CAB.shape[0],X:X+CAB.shape[1]]=CAB
    if rider is not None: x0,y0,x1,y1=box(rider); im=stick(im,rider,h/(y1-y0),(x0+x1)/2,y1,LX+LW/2,y+WH+1,0,flip)
    return im
def house2(cab,rider,lit,people,lamp,up=True,say=None):
    """cab: y of the cabin; lit: windows with their light on, (column,floor)"""
    im=PL.copy()
    for nm,i,j,p in people: im=who(nm,im,i,j,p)
    for i in range(3):
        for j in range(5):
            if (i,j) not in lit and not(i==2 and j==4): s=win(im,i,j,1); g=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(g*.6+im[s]*.4)*.10
    im=cabin(im,cab,rider)
    def lamps(c):
        for j in range(5): c.arc(LM,RY[j]+WH/2,9,0,7); fill(c,(1,.83,.25) if j==lamp else (.20,.24,.36),4)
        x=LX+LW/2; s=1 if up else -1; c.move_to(x,76-s*14); c.line_to(x+20,76+s*12); c.line_to(x-20,76+s*12); c.close_path(); fill(c,(1,.83,.25),5)
    im=paint(im,lamps); X0,Y0=118+(958-DENT[0])*.40,1500
    im=paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for part in ("back","front"): im=stick(im,don_car(part),.40,958,1010,X0,Y0)
    im=stick(im,ruby(16),.37,463,1780,842,1925)
    if say: im=paint(im,say)
    return im.clip(0,255)
def bubble(t,x,y,w,h,tx,ty,size=34):
    def f(c):
        c.new_path(); r=22; [c.arc(*a) for a in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path(); fill(c,(1,.99,.95),6)
        c.move_to(x+w-5,y+h*.35); c.line_to(tx,ty); c.line_to(x+w-5,y+h*.72); c.set_source_rgb(1,.99,.95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.rectangle(x+w-12,y+h*.35+3,10,h*.37-6); c.set_source_rgb(1,.99,.95); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    return f
fil=lambda n: rgba("/home/claude/ag/heist/filipe/pozos/"+n)
CAIN=rgba(N+"D/smile_L_01.png")
R_,C_,O_,M_,T_,V_=("robot",2,0,1),("cain",2,1,1),("otto",0,4,2),("must",1,3,1),("tv",2,3,1),("vale",1,2,1)
A={(2,0)}; B=A|{(2,1)}; C=B|{(0,4)}; D=C|{(1,3),(2,3)}; E_=D|{(1,2)}
FR=[("1",lambda:house2(RY[0],CAIN,A,[R_],0,False)),("2",lambda:house2(RY[4],fil(RIDER),C,[R_,C_,O_],4)),("3",lambda:house2(RY[2],fil(RIDER),E_,[R_,C_,O_,M_,T_,V_],2)),("4",lambda:house2(RY[0],fil(RIDER),E_,[R_,C_,O_,M_,T_,V_],0,True,bubble("Zero results.",232,236,300,96,620,282,43)))]
if __name__=="__main__":
    S=[]
    for n,f in FR: q=cv2.resize(f().astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA); cv2.imwrite("Going_Up_%s.png"%n,q); S.append(q)
    L=np.full((1920+40,4*1080+5*20,3),235,np.uint8)
    for i,q in enumerate(S): L[20:1940,20+i*1100:1100+i*1100]=q
    cv2.imwrite("Going_Up_langai.png",cv2.resize(L,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
