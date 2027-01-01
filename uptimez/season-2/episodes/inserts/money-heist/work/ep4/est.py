"""One Sip: the establishing shot, one picture that holds the whole film   python3 est.py"""
from lib4 import *
def wall():
    b=cv2.imread(S+"bld.png"); z=W/941; b=cv2.resize(b,(W,int(round(1672*z))),interpolation=cv2.INTER_CUBIC).astype(np.float32); b=b[int(150):]; n=H-len(b); t=b[-3:-2]; g=np.repeat(cv2.GaussianBlur(t,(0,0),40),n+4,0); return np.vstack([b[:-4],g])[:H]
X0=866
def est(pam_dx=0,fy=800,who=("virve_sonas",3),crew=True):
    im=wall()
    # Pam behind the fourth pane: her desk, her cup; the frame of the window goes over her
    q=pam("D_basic",14); pane=im[200:420,560:740].copy(); im=put(im,q,.62,655+pam_dx,424); im=draw(im,lambda c:(c.rectangle(560,352,262,56),fill(c,(.42,.24,.14),5),c.rectangle(560,346,262,14),fill(c,(.62,.38,.22),4)))
    ref=wall(); im[:,545:568]=ref[:,545:568]; im[:,704:722]=ref[:,704:722]; im[:,863:]=ref[:,863:]; im[404:520]=ref[404:520]
    yy=396; im=draw(im,lambda c:rope(c,[(812,372),(X0-8,388),(X0,402),(X0,fy-60),(X0,fy+330)],7))
    im=draw(im,lambda c:(c.rectangle(X0-22,398,44,12),fill(c,(.35,.38,.50),4)))
    f=cell(*who); im=put(im,f,.62,X0-22,fy+150,ax=.5,ay=.72) if 0 else im
    # the thief: his rope lies on ours
    x0,y0,x1,y1=box(f); a=f[...,3]>.5; top=int(np.median(np.where(a[y0+4])[0])); k=.60; im=put_at(im,f,k,top,y0,X0,fy-120)
    im=put(im,bag(),.105,X0,fy+372); c_=car(); im=put(im,c_,.50,1080,1712,ax=1.)
    if crew:
        r=ruby(5); im=put(im,r,.29,452,1640); 
        cm=camman().copy(); scr=cv2.resize(im[1000:1000+int(640*220/292),150:790].clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA).astype(np.float32); cm[272:474,347:623,:3]=scr
        for x,y,dx,dy in ((368,295,1,1),(602,295,-1,1),(368,452,1,-1),(602,452,-1,-1)): cv2.line(cm,(x,y),(x+34*dx,y),(235,235,235,1.),4); cv2.line(cm,(x,y),(x,y+26*dy),(235,235,235,1.),4)
        im=put(im,cm,.62,0,H+40,ax=0.)
    return im
def put_at(im,p,k,px,py,x,y): M=np.float32([[k,0,x-px*k],[0,k,y-py*k]]); w=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR); return im*(1-w[...,3:])+w[...,:3]
if __name__=="__main__": cv2.imwrite(HERE+"est_v1.png",est().clip(0,255).astype(np.uint8))
