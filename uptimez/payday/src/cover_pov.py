"""PAYDAY POV covers (24 Dec), same dressing as cover_payday (plain lit wall, gold Lilita One, UPTIMEZ once), drawn with the film's own figures, never a film frame.
  up      Sofia on the throne, Don under her looking up
  busy    all three have just seen who is in the lift; only her finger shows
  coffee  Dad, caught with an open bag, drinks coffee off a banknote
python3 cover_pov.py <look_seated sheet> <faces dir> [names] -> ../covers"""
import sys;S_,FD=sys.argv[1:3];WHICH=sys.argv[3:] or ['up']          # Tomas's pick, 24 Dec; busy and coffee stay as spares
sys.argv=['x','film',S_,FD]
import pov_board as P,film as FM,cairo,cv2,numpy as np,math
sys.argv=['x'];import cover_payday as C,motion_test3 as M,floors2 as F2
from world import Ctx,rect,fill,INK,FLOOR,desk
def don(c,z,px,py,face,lean=0.):
    """Don alone, his feet's middle on (px, py)"""
    fl=FLOOR[2];keep=M.face,M.keys,M.soot,M.DEAD[0];M.DEAD[0]=None;M.face=lambda q:(face,'full');k0=M.keys;M.keys=lambda q,K:(8.,0.) if K[0][1]==(24.,108.) else k0(q,K);M.soot=lambda*a,**k:None
    c.save();c.translate(px,py);c.rotate(lean);c.scale(z,z);c.translate(-262,-fl)
    try:FM.body(c,fl,11.6,'restR')
    finally:M.face,M.keys,M.soot,M.DEAD[0]=keep;c.restore()
def throne(c,z,px,top,face):
    """Sofia on it, as in the film (pov_board.outside); the crown's tip on y = top"""
    k=Ctx(c,0);c.save();c.translate(px,top);c.scale(z,z);c.translate(-305,-278);DP=P.DP;DP.ARMS_ON[0]=();DP.TAG[0]=False;DP.ceo_chair(k,305,1125,1.86);DP.ARMS_ON[0]=(-1,1)
    for x in(-1,1):rect(k,305+x*139-13,866,26,200,(.86,.66,.20),61,shadow=False,lw=2.6)
    q=1.12;X,Y=305-252*q,960-504*q
    c.new_path();c.move_to(X+316*q,Y+6);c.curve_to(X+340*q,Y-14,X+375*q,Y-14,X+399*q,Y+6);c.set_source_rgb(*P.CAP);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    c.save();c.rectangle(X+40*q,Y-10,424*q,540*q);c.clip();c.translate(X,Y);c.scale(q/P.u,q/P.u);c.set_source_surface(P.FC.get(face) or P.sofia(face),0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore();
    c.new_path();c.move_to(X+384*q,Y-5*q);c.curve_to(X+396*q,Y-3*q,X+406*q,Y+2*q,X+414*q,Y+14*q);c.line_to(X+405*q,Y+14*q);c.line_to(X+386*q,Y+9*q);c.close_path();c.set_source_rgb(*P.CAP);c.fill()          # the ponytail's corner, cut by its sheet
    c.set_source_rgb(*INK);c.set_line_width(3.8);c.set_line_cap(1);c.new_path();c.move_to(X+379*q,Y-7*q);c.curve_to(X+394*q,Y-4.5*q,X+405*q,Y+0*q,X+415*q,Y+15*q);c.stroke()
    c.new_path();c.move_to(X+192*q,Y+51*q);c.curve_to(X+222*q,Y+33*q,X+270*q,Y+27*q,X+312*q,Y+42*q);c.set_line_width(3.4);c.stroke();c.set_line_cap(0)
    P.gem(c,X+384*q,Y+407*q,4.8,4.3,.2,lw=1.8);P.gem(c,X+360.5*q,Y+385*q,4.2,3.8,.2,lw=1.8);c.restore()
def clean(s,box):
    """light specks of the sheet left on the throne's dark back"""
    s.flush();a=np.ndarray((1920,1080,4),np.uint8,s.get_data());x0,y0,x1,y1=box;r=a[y0:y1,x0:x1,:3];m=cv2.medianBlur(r.copy(),17);g=r.max(-1).astype(int);d=(m.max(-1)<64)&(g-m.max(-1)>14)&(g-r.min(-1)<45);yy,xx=np.indices(d.shape);d&=~((np.abs(xx+x0-547)<176-np.maximum(0,yy+y0-1040)*.9)&(yy+y0<1165));r[d]=m[d];s.mark_dirty()
def dad(c,z,px,py,draw):
    """Dad's desk front middle on (px, py)"""
    c.save();c.translate(px,py);c.scale(z,z);c.translate(-275,-FLOOR[0]);draw(c,21.);c.restore()
def client(c,z,px,py):
    kh,F2.client_head=F2.client_head,lambda c_,f_,l_:kh(c_,'puzzled',(0,.1));kp,F2.pendant=F2.pendant,lambda*a,**k:None
    c.save();c.translate(px,py);c.scale(z,z);c.translate(-275,-FLOOR[1])
    try:F2.client2(c,'arrive')
    finally:F2.client_head,F2.pendant=kh,kp;c.restore()
def hand(c,z,px,py,rot=0.):
    """her hand (ranka_v3), the fingertip on (px, py)"""
    s=P.HAND2['red'];c.save();c.translate(px,py);c.rotate(rot);c.scale(z,z);c.translate(-893*2,-(264+20)*2);c.set_source_surface(s,0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
def up():
    s,c=C.stage(cy=900);throne(c,1.66,540,545,315);clean(s,(285,900,775,1430));don(c,2.45,540,2338,34);return C.done(s,'pov_up',['GOING UP.'],186,y=470)
def busy():
    s,c=C.stage(cy=1000);client(c,1.95,782,1440);dad(c,1.95,258,1440,P.dad_counts(2,True));don(c,2.75,560,2240,49);hand(c,.50,455,1610,-.2);return C.done(s,'pov_busy',['LOOK BUSY.'],176,y=470)
def coffee():
    s,c=C.stage(cy=1000)
    def d(c_,t):
        dr=P.dad_room;P.dad_room=lambda c1,b,k:dr(c1,b,'open')
        try:P.dad_sips(True)(c_,t)
        finally:P.dad_room=dr
    dad(c,3.15,490,1690,d);C.floor(c,1690);return C.done(s,'pov_coffee',['JUST COFFEE.'],158,y=460)
if __name__=='__main__':
    ims=[(n,globals()[n]()) for n in WHICH];import os;b=C.OUT+'/cover_payday_checks.png';q=cv2.imread(b);C.checks(ims);os.rename(b,C.OUT+'/cover_payday_pov_checks.png');cv2.imwrite(b,q)
