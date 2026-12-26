import sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
from sheet_money import *
def rkey(f):
    a=cv2.resize(cv2.imread(G_+f),(1920,1080),interpolation=cv2.INTER_AREA); q=a.astype(int); m=((q[...,0]>140)&(q[...,2]>140)&(q[...,1]<110)&(np.minimum(q[...,0],q[...,2])-q[...,1]>70)).astype(np.uint8)
    return np.dstack([a,cv2.GaussianBlur(cv2.erode((1-m)*255,np.ones((3,3),np.uint8)),(3,3),0)])
T_=rkey('ruby_note_take.jpg'); r=RM.Rig(); r.hand=RM.piece(T_,[(707,440),(707,478),(712,540),(990,540),(990,330),(760,330),(724,425)])
AT=(-470,TY+120); tx=800; n=30
def count(n,lift=0,a=0.):
    top=TY-24-15*n-34; im=over_(np.zeros((H,W,3),np.uint8),cairo_layer(booth)); im=over_(im,cairo_layer(table)); im=over_(im,cairo_layer(lambda c:MT.tower(c,tx,TOP,n)))
    nc=np.array([(tx+6-AT[0])/RK,1080+(top+8-lift-AT[1])/RK]); w=nc-np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])@np.array([235.,9.]); a1,a2=r.solve(w); o=r.draw(a1,a2,r.a0[2]+a,1.); print(n,'reach',np.linalg.norm(w-RM.SH),'elbow',r.elbow)
    q=cv2.warpAffine(o,np.float32([[RK,0,AT[0]],[0,RK,AT[1]-1500*RK]]),(W,H),flags=cv2.INTER_AREA); im=over_(im,q)
    return live_(over_(im,cairo_layer(lambda c:(c.rectangle(0,TY-40,672,900),c.clip(),table(c)))))
cv2.imwrite(sys.argv[3] + '/r.png',np.hstack([count(12,20)[230:1530],count(30,12)[230:1530]]))
# next work frame: her hand without the note, the tower at her fingertip
