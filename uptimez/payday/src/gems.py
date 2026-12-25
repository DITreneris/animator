"""Gemini cut-outs for PAYDAY: Father C1/C2 whole, the Client from S7+S15+S16, Don's hands D1/D8/D15, the robot's grippers D8/D9."""
import payday_paths as PTH
import cv2,numpy as np,cairo,math
import gem_cut as G
U=G.UP
R=lambda n:cv2.imread(PTH.OUT+f'/gem/{n}_raw.png')
def alpha(a,m,er=5):
    m=cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(er,er))) if er else m.astype(np.uint8);return G.rgba(a,m)
def fig(n,tol=16,er=13):a=R(n);return alpha(a,G.figure(a,tol),er)
def surf(o):
    p=o.astype(np.float32);p[...,:3]*=p[...,3:]/255;q=np.ascontiguousarray(p.round().astype(np.uint8));s=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0]);_K.append(q);return s
_K=[]
def crop(o,b):x0,y0,x1,y1=[int(v*U) for v in b];return o[y0:y1,x0:x1].copy()
def put(c,s,x,y,sc,anchor,ang=0.,flip=False):
    """the cut's source pixel `anchor` lands on (x, y); sc = world units per source pixel"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale((-1 if flip else 1)*sc/U,sc/U);c.set_source_surface(s,-anchor[0]*U,-anchor[1]*U);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
# ---- Father
FA={k:surf(fig(k)) for k in('f1','f2')}
# ---- the Client: left half (hand on the desk / signing), right half (the fist up), no head, no badge
DESK=200
def lefthand(n,x1,paper=True):
    """what lies in front of the desk: the hand, the pen, the sheet"""
    a=R(n);hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);bgr=a.astype(int);y0=int((DESK+1)*U)
    sk=(hsv[...,2]>172);pap=(hsv[...,1]<45)&(hsv[...,2]>150);m=((sk&(hsv[...,1]>=45))|pap) if paper else (sk&(hsv[...,1]>=45)&(hsv[...,0]<20))|((hsv[...,1]<45)&(hsv[...,2]>150)&(np.arange(a.shape[1])[None]<62*U));m[:y0-10]=0;m[:,int(x1*U):]=0;m[:,:int(44*U)]=0
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
    q,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,q) if st[i,4]>4000]).astype(np.uint8);return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(bool)
def half(n):
    a=R(n);f=G.figure(a);f[int(DESK*U):]=False;f=cv2.erode(f.astype(np.uint8),np.ones((7,7))).astype(bool);return a,f
def client_body(left,sheet_x,paper=True):
    a,f=half(left);b,g=half('s15');dx=int(4*U);b=np.roll(b,dx,1);g=np.roll(g,dx,1)
    # the pen above the fist and its shake lines go: the screwdriver is drawn there
    H,W=f.shape;yy,xx=np.mgrid[0:H,0:W];xs,ys=xx/U,yy/U
    g&=~((xs>172)&(ys<104.5));out=a.copy();m=f&~((ys<125)&(xs>70)&(xs<164))
    pass
    rgt=((xs>137)&(ys>=126))|(xs>=158);out[rgt]=b[rgt];m[rgt]=g[rgt];m&=~((ys<124)&(xs<158))
    q=cv2.cvtColor(out,cv2.COLOR_BGR2HSV);pen=(xs>176)&(xs<200)&(ys>102)&(ys<142)&(q[...,2]>46)&(q[...,2]<135)&((q[...,1]<95)|((q[...,0]>18)&(q[...,0]<34)));pen&=(np.abs((xs-(203+(189-203)*(ys-96)/41.)))<4.6);pen=cv2.morphologyEx(pen.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)));pen=cv2.morphologyEx(pen,cv2.MORPH_CLOSE,np.ones((15,15)));n_,l_,st_,_c=cv2.connectedComponentsWithStats(pen);pen=l_==1+np.argmax(st_[1:,4]);out[pen]=(51,191,245)
    cv2.fillPoly(out,[np.array([(143,158),(166,158),(166,183),(143,183)],int)*U],[int(v) for v in np.median(out[int(186*U):int(192*U),int(148*U):int(156*U)].reshape(-1,3),0)])
    body=G.rgba(out,m);fr=R(left);hand=G.rgba(fr,lefthand(left,sheet_x,paper));return surf(body),surf(hand)
CL={'sign':client_body('s7',167),'rest':client_body('s16',106,False)}
# ---- Don's hands: skin, creases, outline
def don_hand(n,box,cut=None,grow=10):
    a=R(n);m=G.skin(a,box,(0,30,150),(25,140,255),grow)
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);sk=(hsv[...,0]<22)&(hsv[...,1]>38)&(hsv[...,2]>135);ink=hsv[...,2]<118
    m=(m&(sk|ink)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));n_,l_,st_,_c=cv2.connectedComponentsWithStats(m);m=l_==1+np.argmax(st_[1:,4])
    if cut is not None:
        H,W=m.shape;yy,xx=np.mgrid[0:H,0:W];m&=cut(xx/U,yy/U)
    return surf(G.rgba(a,m))
DH={'fist':(don_hand('d15',(206,134,292,194)),(233,166),0.),'palm':(don_hand('d8',(12,176,68,216)),(50,196),math.pi-.12),
    'restL':(don_hand('d1',(70,226,106,280)),(88,248),math.pi/2),'restR':(don_hand('d1',(200,226,236,280)),(219,248),math.pi/2)}
# ---- the robot's grippers
_r8=fig('r8');_r8[:,int(62*U):]=0;_r8[int(228*U):]=0;_r8[:int(178*U)]=0
_r9=fig('r9');_r9[:,:int(219*U)]=0;_r9[:int(200*U)]=0
_r6=fig('r6');_r6[:,int(60*U):]=0;_r6[int(204*U):]=0
RB={'open':surf(_r8),'sheet':surf(_r9),'point':surf(_r6)}
if __name__=='__main__':
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1600,900);c=cairo.Context(s);c.set_source_rgb(.55,.62,.85);c.paint()
    put(c,CL['sign'][0],200,300,2.2,(117,200));put(c,CL['sign'][1],200,300,2.2,(117,200));put(c,CL['rest'][0],700,300,2.2,(117,200));put(c,CL['rest'][1],700,300,2.2,(117,200))
    for i,(k,(q,a,_)) in enumerate(DH.items()):put(c,q,150+i*180,600,3,a)
    put(c,RB['open'],1000,600,3,(60,215));put(c,RB['sheet'],1150,560,2.5,(228,212));put(c,RB['point'],1500,600,3,(57,190))
    s.write_to_png(PTH.OUT+'/gem/test.png')
