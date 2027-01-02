"""Going Down, the fifth patch (2 Jan 2027), on top of pataisymai_4d.py (v4): one rope everywhere, 2.24-3.0 s. No older file is touched. The same commands."""
import sys,math; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_4")
import pataisymai_4d as P4d,cv2,numpy as np,cairo; G,K4,b=P4d.G,P4d.K4,P4d.b; P4c=P4d.P4c; P4b,P4=P4c.P4b,P4c.P4
# 1. the rope that falls: One Sip's own rope (s3/v4/os3d_scena.py virve, kutas): its thickness, colour and twist, its frayed ends          2.52-3.0 s
_s=open("/home/claude/ag/heist/serijos/s3/v4/os3d_scena.py").read(); R=dict(math=math,np=np,INK=(.09,.05,.06),ROPE=(.845,.645,.385),RW=3.72); exec(_s[_s.index("def virve("):_s.index("def mazgas(")],R)
def thin(c,P):
    for (x,y),(x1,y1) in ((P[0],P[1]),(P[-1],P[-2])): d=math.hypot(x-x1,y-y1) or 1; R["kutas"](c,x,y,(x-x1)/d*8,(y-y1)/d*8)
    R["virve"](c,P)
P4.thin=thin
# 2. the falling pose (fk_501): its pinkish rope in the gold of the other sheets; its flat cut top gets the drawn frayed end of sheet krenta, as in the picture before          2.24-2.52 s
TOP=40; KE=.43/.47
def _p501():
    p=b.g(501).copy() if hasattr(b,"g") else P4b.K2.g(501).copy(); h,w=p.shape[:2]; m=np.zeros((h,w),np.float32)
    for Q in ([(104,-2),(128,-2),(128,97),(124,101),(110,104),(104,100)],[(143.5,157),(147.5,153.5),(152,162),(160,174),(176,180),(196,170),(206,150),(222,122),(244,106),(262,96),(282,96),(282,122),(262,118),(240,126),(226,142),(212,172),(196,186),(176,194),(156,184),(146,170),(141,159)]): cv2.fillPoly(m,[np.int32(np.float32(Q)*16)],1.,cv2.LINE_AA,4)
    a=np.maximum(p[...,3:],.05); c=p[...,:3]/a; B,Gr,Rd=c[...,0],c[...,1],c[...,2]; t=np.clip((Rd-B-14)/18,0,1)*np.clip((Rd-B<130)*1.,0,1)*m; t=cv2.GaussianBlur(t.astype(np.float32),(0,0),.6)[...,None]
    n=(c*np.float32(GAIN)).clip(0,255); p[...,:3]=(c*(1-t)+n*t)*p[...,3:]
    o=np.zeros((h+TOP,w,4),np.float32); o[TOP:]=p; e=b.cell("krenta",2)[94:136,290:336].copy(); M=np.float32([[KE,0,113.6-22.8*KE],[0,KE,TOP+3-42*KE]]); q=cv2.warpAffine(e,M,(w,h+TOP),flags=cv2.INTER_AREA); k=q[...,3:]; return (o*(1-k)+q).astype(np.float32)
GAIN=(.90,1.17,1.10); _c=[]
body0=P4b.body
def body(im,n,x,y,k,rot=0):
    if n!=501: return body0(im,n,x,y,k,rot)
    if not _c: _c.append(_p501())
    cx,cy=P4b.cen(501); return K4._st(im,_c[0],k,cx,cy+TOP,x,y,rot)
P4b.body=body
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(P4._src).read().split('if __name__=="__main__":')[1]),G.__dict__)
