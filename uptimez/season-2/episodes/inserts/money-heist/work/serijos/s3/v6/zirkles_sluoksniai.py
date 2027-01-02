"""Žirklės ir virvė Pam_kerpa_2b piešinyje (bendra 3 ir 4 serijai): virvė eina TARP geležčių – viršutinė prieš ją, apatinė už jos.
  sluoksniai(p)       p = pam2(1) (BGRA, padauginta, lapo taškais): atvertos, piešinio taškai nekeisti, pridėtas tik viršutinės geležtės tarpas virš virvės ir kniedė
  sluoksniai(p,a)     geležtės (daiktas, ne ranka) susiveria: a = puskampis laipsniais; atvertos 30, suvertos 3"""
import cv2,cairo,math,numpy as np
PV=(297.,629.); INK=(.20,.065,.13); PL=(.715,.735,.745); SV=(.89,.89,.89)
def _vekt(p,f):
    h,w=p.shape[:2]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_join(1); f(c); s.flush(); b=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); a=b[...,3:]/255; return np.dstack([p[...,:3]*(1-a)+b[...,:3],p[...,3:]*(1-a)+a]).astype(np.float32)
def _gelezte(c,a,s):
    """s=-1 viršutinė, +1 apatinė; a – kampas nuo virvės ašies"""
    c.save(); c.translate(*PV); c.rotate(math.radians(s*a)); c.scale(1,s)
    def kelias(): c.new_path(); c.move_to(-16,5); c.line_to(-14,-9); c.line_to(10,-9); c.line_to(104,-7); c.curve_to(112,-5,112,-3,104,1); c.curve_to(88,9,66,11,40,11); c.line_to(0,11); c.close_path()
    kelias(); c.set_source_rgb(*PL); c.fill(); c.save(); kelias(); c.clip(); c.rectangle(6,-9,104,5); c.set_source_rgb(*SV); c.fill(); c.restore(); kelias(); c.set_source_rgb(*INK); c.set_line_width(4.6); c.stroke(); c.restore()
def _kniede(c): c.new_path(); c.arc(*PV,4.6,0,7); c.set_source_rgb(.80,.81,.82); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.); c.stroke()
def sluoksniai(p,a=None):
    p=p.copy()
    if a is None:
        def f(c): c.rectangle(270,614.5,100,29); c.clip(); _gelezte(c,30.5,-1); _kniede(c)
        return _vekt(p,f)
    v=p[612:646,282:].copy(); o=p.copy(); y0=p[549:553].mean(0)                                                    # palaidinės stulpeliai (plokštė, siūlės) po geležtėmis
    m=np.zeros(p.shape[:2],np.float32); [cv2.fillPoly(m,[np.int32(q)],1.) for q in ([(297,611),(366,561),(404,563),(404,586),(338,618)],[(298,640),(350,640),(404,664),(404,686),(364,684)])]; m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; p=p*(1-m)+y0[None]*m
    b=o[629:651,366:388]; k=np.zeros((22,22),np.float32); cv2.circle(k,(11,11),9,1.,-1); k=cv2.GaussianBlur(k,(0,0),.7)[...,None]; col=(.975,.84,.87)
    def saga(c): c.arc(377,581,8,0,7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.20,.065,.24); c.set_line_width(3.2); c.stroke()
    p=_vekt(p,saga); p=_vekt(p,lambda c:_gelezte(c,a,1)); q=p[612:646,282:]; r=np.zeros(q.shape[:2],np.float32); r[3:31]=1; r=cv2.GaussianBlur(r,(0,0),.6)[...,None]; p[612:646,282:]=q*(1-r)+v*r; return _vekt(p,lambda c:(_gelezte(c,a,-1),_kniede(c)))
